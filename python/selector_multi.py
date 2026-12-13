# -----------------------------
# --    selector_multi.py    --
# -----------------------------
# description: Provide a keyboard-driven multi-select list for curses terminal programs.
#
# This file is meant to be imported by Python programs, not run directly.
# Consumer repositories vendor it with bin/sync-standards and add its directory
# to sys.path before importing it.
#
# It has two layers:
#
#	MultiSelect	selection state and key handling, with no drawing. Programs
#			that draw their own screens feed it keys and read its cursor,
#			marks, filter and scroll position.
#	select_many()	a ready-made full-screen picker built on MultiSelect, with a
#			confirmation step before it returns.
#
# Keys (docs/selectors-and-menus.md):
#
#	j / k, Up / Down		move
#	Page Up / Page Down, g / G	move a page, or to the top or bottom
#	Space				mark or unmark the row under the cursor
#	a				mark or unmark every row shown
#	/				filter by typed text; Enter or Esc ends typing
#	Enter				submit the marked rows, or the current row
#	q, Esc				quit (Esc first clears a filter)
#
# Marks are kept by row index, so they survive filtering. Uses only the
# standard library; curses is not available on Windows.

import curses
import locale
import os
import sys

__all__ = ["MultiSelect", "NotInteractive", "is_interactive", "select_many"]

ENTER_KEYS = ("\n", "\r", curses.KEY_ENTER)
BACKSPACE_KEYS = (curses.KEY_BACKSPACE, "\x7f", "\b")


class NotInteractive(Exception):
	"""Raised by select_many() when stdin or stdout is not a terminal."""


def is_interactive():
	"""Return True when a picker can draw and read keys."""
	return sys.stdin.isatty() and sys.stdout.isatty()


class MultiSelect:
	"""Selection state for a list of rows, driven by handle_key().

	rows is a list of strings; the filter matches them case-insensitively
	(casefold). Indexes returned by visible(), current(), marked and chosen()
	refer to positions in rows. A program may assign new rows at any time;
	clear marked when the new rows are a different list, since marks are
	indexes. To sort the same rows, use reorder(), which keeps marks and the
	cursor on their rows.
	"""

	def __init__(self, rows):
		self.rows = list(rows)
		self.marked = set()
		self.cursor = 0
		self.top = 0
		self.query = ""
		self.searching = False

	def visible(self):
		"""Indexes of the rows that match the filter, in order."""
		query = self.query.casefold()
		return [index for index, row in enumerate(self.rows) if query in row.casefold()]

	def current(self):
		"""Index of the row under the cursor, or None when no row is shown."""
		shown = self.visible()
		if not shown:
			return None
		self.cursor = max(0, min(self.cursor, len(shown) - 1))
		return shown[self.cursor]

	def chosen(self):
		"""The marked rows, or the current row when nothing is marked."""
		if self.marked:
			return set(self.marked)
		current = self.current()
		return set() if current is None else {current}

	def hidden_marks(self):
		"""How many marked rows the filter is hiding."""
		shown = set(self.visible())
		return len([index for index in self.marked if index not in shown])

	def reorder(self, order):
		"""Put the rows in a new order.

		order lists every current row index once, in the new order. Marks
		and the row under the cursor follow their rows, so a program can
		sort without losing the operator's place.
		"""
		order = list(order)
		if sorted(order) != list(range(len(self.rows))):
			raise ValueError("reorder() needs each row index exactly once.")
		current = self.current()
		position = {old: new for new, old in enumerate(order)}
		self.rows = [self.rows[old] for old in order]
		self.marked = {position[old] for old in self.marked}
		if current is not None:
			self.cursor = self.visible().index(position[current])

	def handle_key(self, key, page=10):
		"""Apply one key from curses get_wch().

		Returns "submit" for Enter, "quit" for q or Esc, and None otherwise.
		Keys this class doesn't use return None and change nothing, so a
		program can handle its own keys first or after.
		"""
		if self.searching:
			if key in ENTER_KEYS or key == "\x1b":
				self.searching = False
			elif key in BACKSPACE_KEYS:
				self.query = self.query[:-1]
			elif isinstance(key, str) and key.isprintable():
				self.query += key
			self.cursor = 0
			return None

		shown = self.visible()
		if key == "q":
			return "quit"
		if key == "\x1b":
			if self.query:
				self.query = ""
				self.cursor = 0
				return None
			return "quit"
		if key in ENTER_KEYS:
			return "submit" if self.chosen() else None

		if key in ("j", curses.KEY_DOWN):
			self.cursor += 1
		elif key in ("k", curses.KEY_UP):
			self.cursor -= 1
		elif key == curses.KEY_NPAGE:
			self.cursor += page
		elif key == curses.KEY_PPAGE:
			self.cursor -= page
		elif key in ("g", curses.KEY_HOME):
			self.cursor = 0
		elif key in ("G", curses.KEY_END):
			self.cursor = len(shown) - 1
		elif key == "/":
			self.searching = True
		elif key == " " and shown:
			self.marked ^= {self.current()}
		elif key == "a" and shown:
			if all(index in self.marked for index in shown):
				self.marked.difference_update(shown)
			else:
				self.marked.update(shown)
		self.cursor = max(0, min(self.cursor, len(shown) - 1))
		return None

	def window(self, height):
		"""Visible indexes that fit in height lines, scrolled to the cursor."""
		shown = self.visible()
		self.current()
		height = max(1, height)
		if self.cursor < self.top:
			self.top = self.cursor
		elif self.cursor >= self.top + height:
			self.top = self.cursor - height + 1
		self.top = max(0, min(self.top, max(0, len(shown) - height)))
		return shown[self.top:self.top + height]


def _count(number, noun):
	singular, plural = noun
	return f"{number:,} {singular if number == 1 else plural}"


def _put(screen, y, text, attr=0):
	_, width = screen.getmaxyx()
	try:
		screen.addnstr(y, 0, text, width - 1, attr)
	except curses.error:
		pass


def _run(screen, state, title, confirm, noun, mark_color):
	try:
		curses.curs_set(0)
	except curses.error:
		pass
	mark_attr = curses.A_BOLD
	help_attr = 0
	if curses.has_colors() and "NO_COLOR" not in os.environ:
		curses.start_color()
		try:
			curses.use_default_colors()
			background = -1
		except curses.error:
			background = curses.COLOR_BLACK
		curses.init_pair(1, mark_color, background)
		curses.init_pair(2, curses.COLOR_CYAN, background)
		mark_attr = curses.color_pair(1)
		help_attr = curses.color_pair(2)

	confirming = None
	while True:
		screen.erase()
		height, width = screen.getmaxyx()
		list_height = height - 5
		if height < 8 or width < 40:
			_put(screen, 0, "Make the window a little bigger.")
		else:
			_put(screen, 0, title, curses.A_BOLD)
			status = f"{_count(len(state.rows), noun)}, {len(state.marked):,} marked"
			if state.query or state.searching:
				status += f"   filter: {state.query}" + ("_" if state.searching else "")
			_put(screen, 1, status)

			rows = state.window(list_height)
			if not rows:
				_put(screen, 3, f"  Nothing matches '{state.query}'.")
			current = state.current()
			for line, index in enumerate(rows):
				mark = "[x]" if index in state.marked else "[ ]"
				attr = mark_attr if index in state.marked else 0
				if index == current:
					attr |= curses.A_REVERSE
				_put(screen, 3 + line, f" {mark} {state.rows[index]}", attr)

			if confirming is not None:
				_put(screen, height - 1, confirming, curses.A_BOLD)
			elif state.searching:
				_put(screen, height - 1, "Type to filter.  Enter/Esc: done  Backspace: delete", help_attr)
			else:
				_put(screen, height - 1, "j/k move  Space mark  a all  / filter  Enter choose  q quit", help_attr)
		screen.refresh()

		key = screen.get_wch()
		if key == curses.KEY_RESIZE:
			continue
		if confirming is not None:
			if key in ("y", "Y"):
				return sorted(state.chosen())
			confirming = None
			continue

		action = state.handle_key(key, page=max(1, list_height - 1))
		if action == "quit":
			return None
		if action == "submit":
			if confirm is None:
				return sorted(state.chosen())
			confirming = confirm(len(state.chosen()), state.hidden_marks())


def select_many(rows, title="", confirm=None, noun=("item", "items"), mark_color=curses.COLOR_GREEN):
	"""Show a full-screen picker and return the chosen row indexes.

	rows		strings to show, one per line, in order
	title		bold first line
	confirm		optional function (count, hidden) -> prompt text; when given,
			Enter shows the prompt and only y returns, any other key goes
			back to the list. hidden is how many chosen rows the filter hides.
	noun		(singular, plural) for the status line
	mark_color	curses color for marked rows

	Returns a sorted list of indexes, or None when the operator quits.
	Raises NotInteractive without a terminal, so the caller can fall back to
	plain output. Ctrl-C raises KeyboardInterrupt after the terminal is
	restored.
	"""
	if not is_interactive():
		raise NotInteractive("select_many() needs a terminal on stdin and stdout.")
	# Esc should respond at once, not after curses' default one-second wait.
	os.environ.setdefault("ESCDELAY", "25")
	locale.setlocale(locale.LC_ALL, "")
	state = MultiSelect(rows)
	return curses.wrapper(_run, state, title, confirm, noun, mark_color)
