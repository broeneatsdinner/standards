# Selectors and Menus

This document defines standards for interactive terminal selectors and menus.

## Philosophy

Selectors should make terminal tools easier to operate without sacrificing clarity or safety.

They should provide fast keyboard-driven interaction while keeping choices explicit.

## Use cases

Selectors are useful for:

- choosing files
- choosing directories
- choosing actions
- confirming operational paths
- selecting from generated candidates
- choosing script modes
- presenting safe menus for destructive operations

## Standard controls

Preferred selector controls:

```text
Up / Down       move selection
Enter           confirm selection
q               quit
Esc             quit or cancel
Ctrl-C          abort
```

When appropriate:

```text
Space           toggle selection
/               search or filter
```

## Menu behavior

Menus should:

- show the current selection clearly
- avoid ambiguity
- provide a clear cancel path
- never perform destructive work without confirmation
- return useful status codes
- degrade cleanly when run in non-interactive contexts

## Safety

For destructive or modifying actions, prefer a two-step flow:

1. Select the action or target.
2. Confirm before modifying files or system state.

Dry-run should be the default when a tool moves, renames, deletes, overwrites, or reorganizes files.

## Display

Selector output should be compact and readable.

Use color and highlighting consistently.

Avoid excessive animation inside menus.

## Non-interactive fallback

Interactive tools should provide non-interactive flags when practical.

Examples:

```text
--force
--dry-run
--select
--all
--plain
```

A tool should not require arrow-key interaction if it is intended to be used in scripts or automation.

## Reusable selector libraries

Shared selector behavior should live in clearly named helper files:

```text
shell/selector-interactive.sh
shell/selector-numbered.sh
python/selector_multi.py
```

Use `shell/selector-interactive.sh` for richer arrow-key and keyboard-navigation
menus. Use `shell/selector-numbered.sh` for simpler numbered-choice prompts.
Both choose one item.

Use `python/selector_multi.py` when the operator marks several items, in Python
programs that draw with curses. It has two layers:

- `select_many()` is a ready-made full-screen picker with an optional
  confirmation step. It returns the chosen row indexes, or `None` when the
  operator quits.
- `MultiSelect` holds the cursor, marks, filter, and scroll position and
  handles the keys, but draws nothing. Programs that draw their own screens,
  or have keys of their own, use it directly.
- `MultiSelect.reorder()` sorts the rows in place; marks and the cursor stay
  on their rows.

Project-specific scripts should source or import the appropriate shared
selector library instead of reimplementing menu behavior repeatedly. Consumer
repositories vendor these files with `bin/sync-standards`
(`docs/standards-sync.md`).

## Multi-select controls

Multi-select lists add these keys to the standard controls:

```text
Space           mark or unmark the current item
a               mark or unmark every item shown
/               filter by typed text; Enter or Esc ends typing
Enter           act on the marked items, or the current item if none are marked
Page Up / Down  move a page
g / G           move to the top or bottom
Esc             clear the filter first, then quit
```

Marks survive filtering. When the action modifies anything, confirm it first,
and say how many marked items the filter is hiding.

## Return values

Selectors should return values in a predictable way.

Preferred patterns:

- print the selected value to stdout
- return success when a selection is made
- return non-zero when cancelled or aborted

Example behavior:

```text
stdout: selected item
exit 0: selection made
exit 1: cancelled
exit 130: interrupted
```

## Rule of thumb

A selector should reduce operator friction without hiding what will happen next.
