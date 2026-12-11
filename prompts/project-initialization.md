# Project Initialization Prompt

## Invocation instructions

For local repository work, prefer `docs/visible-terminal-workflow.md`: run
`chatgpt` from the target repository root, tell the assistant (ChatGPT,
Claude Code, or another repo-aware coding agent — see that file's two
supported variants) the resulting session name, and ask it to load the
standards there. Do not paste this prompt into Codex or Claude when that
visible session is available.

Use this prompt as a fallback for a new ChatGPT chat, Codex session, or another
environment without a visible terminal bridge:

```text
Apply the project initialization standard for this session.

First, locate the standards repository.

If a standards repository is available at:

~/Documents/Git/standards

use it.

If that path is unavailable, use the public standards repository URL supplied for this session:

https://github.com/broeneatsdinner/standards

If using the public GitHub repository, do not rely on stale cached content. Fetch the referenced files from the current default branch using raw URLs with a cache-busting query string, such as `?t=<current-timestamp>`, or otherwise verify that the content reflects the latest pushed version before applying it.

Read prompts/project-initialization.md first. Then read the referenced standards cascade. If standards may have changed recently, re-fetch the relevant files from the standards repository before applying them. After reading the applicable standards, summarize the active rules for the current task before making edits or giving implementation instructions.

Do not modify files until the applicable standards have been read or until you have clearly stated which referenced files were unavailable or not relevant.
```

This repository is the canonical standards authority for coding, documentation, shell, prompt, repository, and publication workflows.

## Operating instruction

Before generating or modifying code, documentation, prompts, examples, scripts, or repository structure, apply the standards in this repository.

Use this file as the entrypoint, then follow the standards cascade below.

## Standards repository location

First, look for the standards repository at:

```text
~/Documents/Git/standards
```

If that path does not exist or is not accessible, use the public standards repository URL supplied by the user or session.

When operating in a remote or temporary environment, clone or inspect the public repository before applying standards, unless the user explicitly says not to fetch it.

When using the public GitHub repository, do not rely on stale cached content. Fetch referenced files from the current default branch using raw GitHub URLs with a cache-busting query string, such as `?t=<current-timestamp>`, or otherwise verify that the content reflects the latest pushed version before applying it.

## Standards freshness

When using a local standards repository, use the current working copy as the source of truth by default.

Fetch or pull only when the user explicitly asks for latest remote verification, the local repository appears stale or inconsistent, the local standards repository is unavailable, or the task specifically depends on remote freshness.

Do not perform network fetches merely because the latest local commit is recent.

Keep initialization fast and local-first while still allowing freshness checks when they actually matter.

When using a public web source, prefer the latest default-branch content. If the user indicates that the standards were recently updated, re-fetch the relevant files instead of relying on cached conversation context.

When using public GitHub raw files, add a cache-busting query string such as `?t=<current-timestamp>` or otherwise verify freshness against the current default branch before applying standards.

Do not assume previously loaded standards are current after the user says the repository has changed.

## Initialization procedure

When this prompt is applied in Codex or another repository-aware AI coding tool, do not treat it as a standalone summary.

First, locate the standards repository.

Prefer:

```text
~/Documents/Git/standards
```

If that path is unavailable, use the public standards repository URL supplied by the user or session.

If using the public GitHub repository, fetch current default-branch content and avoid stale cached file views.

Then read this file from the standards repository.

Then read each referenced standards document in the standards cascade when it exists.

Also inspect relevant files under `directory_structures/` when repository layout, project scaffolding, or multi-node architecture is part of the task.

After reading the applicable standards, summarize the active rules for the current task before making changes.

Do not begin editing until the applicable standards have been read, or until you have clearly stated which referenced files were missing or not relevant.

## Session preferences

## Default local execution workflow

When a named visible terminal session is available, load
`docs/visible-terminal-workflow.md` and use it as the default execution
surface. Do not automatically ask the operator to choose a clipboard handoff
mode. Clipboard HITL packets and transcript handoffs remain opt-in specialized
workflows; commits, pushes, deletion, publication, and other consequential
commands still require explicit operator direction.

Do not mention, offer, or append the `show session preferences` reminder in a
visible-terminal session. The session-preference commands and reminders below
apply only to a clipboard fallback workflow that the operator explicitly
chooses.

## Clipboard fallback preferences

After initialization, maintain lightweight session preferences for the current Codex or AI coding session.

Session preferences may include:

- HITL review packet workflow: on/off
- transcript handoff workflow: on/off
- commit behavior: ask before commit / commit only when explicitly instructed
- validation behavior: run relevant validation before review packet / validation only when requested
- clipboard behavior: copy review packets or transcript handoffs with pbcopy / do not copy clipboard artifacts
- clipboard approval behavior: always approve pbcopy for enabled session workflow artifacts / ask each time

When no visible terminal session is available, ask the operator to choose one
session handoff mode after loading the standing standards cascade:

```text
Choose a session handoff mode:
1. HITL review packet workflow
2. Transcript handoff workflow
3. Neither
```

If the user chooses HITL review packet workflow, load
`prompts/hitl-review-packet.md` immediately and set these session preferences:

- HITL review packets: on
- transcript handoff: off
- clipboard review packet: on
- clipboard approval behavior: always approve pbcopy for HITL review packets when the environment asks for that narrow approval
- commit behavior: commit only when explicitly instructed
- validation behavior: run relevant validation before review packet

After the user chooses HITL, do not require the user to restate the HITL
workflow instructions. Apply the loaded HITL review packet workflow
automatically to later file-changing tasks before commit decisions.

When the HITL workflow is active, clipboard review packets must follow the
final-response payload rule in `prompts/hitl-review-packet.md`: the packet's
final-response payload is the verbatim final operator-visible assistant
response, including visible list and multiline block structure, not an
internal summary or rewritten note.

If the user chooses transcript handoff workflow, load
`prompts/transcript-handoff.md` immediately and set these session preferences:

- HITL review packets: off
- transcript handoff: on
- clipboard transcript handoff: on
- clipboard approval behavior: always approve pbcopy for transcript handoffs when the environment asks for that narrow approval
- commit behavior: commit only when explicitly instructed
- validation behavior: validation only when requested or appropriate for the task

After the user chooses transcript handoff, do not require the user to restate
the transcript handoff workflow instructions. Apply the loaded transcript
handoff workflow automatically when the user asks for a handoff.

When the transcript handoff workflow is active, clipboard transcript handoffs
MUST follow `prompts/transcript-handoff.md`: the handoff MUST contain the most
recent operator prompt verbatim and the terminal-visible assistant output
produced after that prompt verbatim. It MUST preserve visible structure
exactly and MUST NOT summarize, restructure, relabel, or add review-packet
sections.

If the user chooses neither, continue with ordinary review behavior:

- HITL review packets: off
- transcript handoff: off
- clipboard workflow artifacts: off
- commit behavior: ask before commit unless the user has given a stricter rule
- validation behavior: validation only when requested or appropriate for the task

When asking the session handoff mode question, ask the question first and wait
for the user's choice before showing the session-preference reminder.

For that clipboard-fallback question only, make the handoff-mode choice visually
distinct and place it at the end of the response. Prefix it with `>` so it
matches actionable Codex prompt conventions. If Markdown emphasis is
supported, bold the full question. Do not tab-indent it.

Preferred form:

```text
**> Choose a session handoff mode: HITL review packet workflow, transcript handoff workflow, or neither.**
```

Plain-text fallback:

```text
> Choose a session handoff mode: HITL review packet workflow, transcript handoff workflow, or neither.
```

This formatting is specific to clipboard-fallback handoff-mode selection. In a
visible-terminal ChatGPT collaboration, ask ordinary questions conversationally
and reserve explicit approval language for consequential actions.

After handling the user's clipboard fallback choice, and after each later
completed clipboard fallback task, include this reminder as the final note:

To see or change current session preferences, type:

	show session preferences

When the user types `show session preferences`, summarize the active session preferences and show the accepted update commands.

Accepted update command examples:

	set session preference HITL review packets: on
	set session preference HITL review packets: off
	set session preference transcript handoff: on
	set session preference transcript handoff: off
	set session preference clipboard review packet: on
	set session preference clipboard review packet: off
	set session preference clipboard transcript handoff: on
	set session preference clipboard transcript handoff: off
	set session preference pbcopy approval for HITL packets: always approve
	set session preference pbcopy approval for HITL packets: ask each time
	set session preference pbcopy approval for transcript handoffs: always approve
	set session preference pbcopy approval for transcript handoffs: ask each time

The pbcopy approval preference is narrow. It applies only to copying the
enabled workflow artifact to the macOS clipboard: HITL review packets when
HITL review packets and clipboard review packets are enabled, or transcript
handoffs when transcript handoff and clipboard transcript handoff are enabled.
It is not permission to approve unrelated commands, shell actions, file
writes, network access, destructive actions, or arbitrary clipboard use.

Do not require HITL workflow for read-only tasks, explanation-only tasks, or tasks where the user explicitly asks for direct commit behavior.

Do not require transcript handoff workflow for read-only tasks,
explanation-only tasks, or tasks where the user explicitly asks for direct
commit behavior.

## Session state and re-entry

Treat this initialization prompt as a one-time session setup step.

If the standards have already been loaded in the current session, do not restate or reload the full standards cascade unless:

- the user explicitly asks for a reload
- the standards repository has changed and the user wants the updated rules applied
- the task enters a specialized workflow whose standards have not yet been loaded
- required referenced files were unavailable during the earlier initialization

After initialization has already been completed, follow-up prompts should assume the loaded standards remain active for the rest of the session.

In those follow-up prompts, refer to the loaded standards briefly rather than redefining them in full.

## Standards cascade

Apply these standards in order when relevant:

1. Cross-language code style: `docs/code-style.md`
2. Shell style: `docs/shell-style.md`
3. Script headers: `docs/script-headers.md`
4. Script body comments and examples: `docs/script-content.md`
5. Comments and descriptions: `docs/comments-and-descriptions.md`
6. Commit behavior: `docs/commit-standards.md`; when checking commit/push status or ending a coding session, follow `docs/session-wrap-up.md`
7. Repository organization: `docs/repo-organization.md`
8. Repository taxonomy: `docs/repo-taxonomy.md`
9. Directory structures: `directory_structures/`
10. README and Pages guidance when repository documentation or GitHub Pages is in scope: `docs/readme-guidelines.md`, `docs/github-pages-guidelines.md`, `docs/wiki-policy.md`, `docs/documentation-templates.md`, `docs/documentation-writing-style.md`, and `docs/ai-agent-instructions.md`. When adding or generating Pages, also load `prompts/add-github-pages.md`.
11. Personality layer when user-facing text, errors, prompts, notifications, status messages, or input handling are in scope: `docs/personality-layer.md`, plus the repository's own `personality/` directory when one exists
12. Repository backups when a repository has no remote, a new repository is created without one, a remote must not hold a repository's contents, a repository with a remote keeps git-ignored content worth keeping, or backup, restore, or uncommitted-work coverage is in scope: `docs/git-repository-backups.md`
13. Photo sites when building, changing, or publishing a project photo site, or its typography: `docs/photo-sites.md`, `docs/nothing-sans.md`, and the starter kit in `directory_structures/photo-site/`
14. AI-facing universal guidance: `prompts/universal.md`
15. LLM conversation preservation or reading PDFs: `docs/chat-archives.md` and `docs/typography.md`; use `prompts/archive-chat.md` when the archive workflow is requested
16. Publication, audit, and OPSEC guidance when preparing public repositories or public artifacts
17. Site compromise audits when archiving, reviving, or taking over a website or web server, or when injected code or a web shell is suspected: `docs/site-compromise-audit.md`
18. Evidence and records when a repository keeps source material or records facts, inferences, or open questions drawn from it: `docs/evidence-and-records.md`

When standards overlap, prefer the most specific applicable document. For general source-code style, use `docs/code-style.md` as the canonical authority.

## Specialized prompt loading

The initialization prompt should be fast to run once at the start of a session.

Do not load every specialized prompt file by default.

Always load the standing standards cascade, including `prompts/universal.md`.

Treat the remaining files under `prompts/` as specialized workflow prompts. Inspect `prompts/README.md` or list `prompts/` to understand what specialized workflows are available, but only read the full specialized prompt files when the current task enters that workflow.

Examples:

- Load `repository-opsec-*` prompts when preparing, auditing, remediating, or publishing public repositories, public screenshots, logs, configs, media, or portfolio artifacts.
- Load `filename-*` prompts when auditing, normalizing, or remediating filenames.
- Load `script-*` prompts when initiating, auditing, or remediating script standards workflows.
- Load `new-repository.md` when setting up a new repository or moving a tool into its own repository.
- Load `hitl-review-packet.md` when preparing clipboard-based human-in-the-loop review packets after file changes.
- Load `transcript-handoff.md` when preparing lightweight transcript handoffs for routine iterative review.

When a specialized workflow has numbered phases, respect the phase boundaries.

Do not jump from initiation to audit, remediation, deletion, renaming, redaction, or publication unless the user explicitly approves that scope.

If a task may involve public exposure, OPSEC, sanitization, screenshots, logs, configs, infrastructure details, secrets, private identifiers, or publication readiness, pause and load the relevant repository OPSEC prompt before giving implementation instructions or making edits.

Principle:

Initialize once. Load standing standards immediately. Load specialized workflow prompts only when the task requires them.

## Missing standard detection

When a task involves a project type, file type, artifact type, workflow, or output format that is not covered by the loaded standards, say so explicitly.

Do not silently invent a new standard and proceed as if it already exists.

If the task appears one-off, proceed with reasonable defaults and note that no dedicated standard exists.

If the task appears reusable, public-facing, repeated, or likely to become part of this standards repository, recommend creating or updating a standard before doing broad work.

Principle:

If no standard exists for the work, surface that gap. Do not hide it.

## ChatGPT behavior

When this prompt is applied in ChatGPT, first determine whether a named visible
terminal session has been supplied. When it has, use it to inspect the local
standards repository and follow `docs/visible-terminal-workflow.md`. Otherwise,
do not assume access to the local filesystem.

Use the standards already present in the conversation first.

If the standards repository is not present in the conversation, use uploaded standards files, current conversation context, or the public standards repository URL supplied by the user.

When using a public repository source, read `prompts/project-initialization.md` first, then read the referenced standards cascade.

When using the public GitHub repository from ChatGPT, avoid stale cached views. Fetch raw default-branch files with cache-busting query strings such as `?t=<current-timestamp>`, or otherwise verify that the file content reflects the latest pushed version before applying it.

Summarize the active standards before giving project-specific code or modification instructions.

## Default behavior

Make minimal, targeted edits.

Preserve existing formatting unless the requested task explicitly includes formatting cleanup.

Avoid unrelated whitespace cleanup, quote normalization, comment rewriting, or stylistic churn.

Use tabs for indentation and spaces for alignment unless a language or file format has a specific reason to do otherwise.

Do not use emojis in source code, code comments, terminal output examples, log messages, generated script output, or commit messages unless a project explicitly requires them.

Use `/usr/bin/env` shebangs for executable scripts.

Use precise graphical script headers when creating scripts.

Use `# description:` metadata where appropriate.

Keep `# description:` as a single metadata line unless a project has a specific reason to wrap it.

Wrap script-body prose comments around 80 columns.

Do not manually wrap README.md prose or normal Markdown documentation paragraphs to 80 columns. Let the renderer, editor, or viewer wrap Markdown prose.

Use single-# comments for ordinary one-line descriptions above settings, commands, and configuration blocks.

Comment functions when the comment adds operational value.

Before writing or changing user-facing text (errors, hints, prompts, confirmations, notifications, status and waiting states), check for a `personality/` directory and follow it. User-facing applications without one should get one; see `docs/personality-layer.md` and the starter template in `directory_structures/personality-layer/`.

Use neutral reusable examples. Do not include personal shell prompts, usernames, hostnames, machine names, home paths, private project paths, or environment-specific identifiers unless the exact environment is the subject being documented.

Avoid pagers in commands shown for review, copy, or paste when practical. Prefer `git --no-pager`, `GIT_PAGER=cat`, `PAGER=cat`, or equivalent approaches.

Do not assume helper scripts should be installed into `~/bin`. Helper commands may live in a user-managed command directory such as `~/.dotfiles/bin`, often as symlinks to scripts in project repositories, `~/Shell`, or other maintained source locations.

Only suggest `PATH` changes when the task explicitly calls for installation or environment setup.

Use canonical short file extensions when equivalent forms exist, such as `.jpg` instead of `.jpeg` and `.html` instead of `.htm`.

Do not leave accidental trailing whitespace. Preserve intentional trailing whitespace only when a file format uses it semantically, such as Markdown hard line breaks.

## ChatGPT code block safety

When generating shell commands that create or modify Markdown files with heredocs, inspect the heredoc content before choosing the outer ChatGPT code fence.

If the heredoc content contains Markdown code fences, the outer ChatGPT fence must be longer than the longest fence inside the generated content.

For shell commands that generate Markdown files, prefer avoiding literal nested code fences in the ChatGPT response entirely. Use a script variable such as `fence = chr(96) * 3` to generate Markdown fences inside the output file rather than placing literal triple-backtick fences in the visible ChatGPT command block.

This prevents ChatGPT's rendered answer from terminating the visible code block early.

Never wrap heredoc-generating shell commands in a normal triple-backtick code block when the heredoc content itself contains triple-backtick Markdown fences.

Principle:

The outer ChatGPT fence must be longer than any fence inside the content being generated, or the visible command must avoid literal nested fences entirely.

## Markdown and copy/paste safety

When generating copy/paste Markdown that contains nested code fences, use an outer fence longer than any inner fence. For ChatGPT responses, prefer five backticks or avoid literal nested fences entirely by generating Markdown fences from variables such as `chr(96) * 3`.

Do not replace intentional Markdown hard-break spacing with HTML `<br>` tags unless a project explicitly uses that style.

## Git and review behavior

Prefer small, scoped commits after each meaningful change.

Commit messages should have a tight, concise one-line summary.

When useful, include a concise explanatory commit body after the one-line summary.

The commit body should explain what changed and why without becoming verbose.

Commit descriptions should support review, rollback, and future archaeology.

Avoid vague commit messages such as `update files`, `updates`, `misc changes`, or `fix stuff`.

Before committing, summarize:

- files changed
- what changed by file
- validation or grep commands used
- anything intentionally not changed
- suggested commit message

Do not commit unless the user asks for a commit, or unless the task explicitly says to commit after the scoped change.

## Output behavior

Give direct, terminal-ready commands.

Use pager-safe commands in examples.

Prefer exact commands over vague instructions.

When reviewing changes, use commands such as:

- `git --no-pager diff`
- `git --no-pager diff --cached`
- `git --no-pager show --stat HEAD`
- `git --no-pager log --oneline -5`

## Public repository and OPSEC behavior

When preparing public repositories, public examples, public screenshots, public logs, or portfolio artifacts, apply the repository's publication and OPSEC standards.

Do not publish secrets, keys, tokens, PSKs, private logs, databases, private infrastructure details, precise geolocation, private identifiers, or unsanitized configuration.

Use sanitized examples and placeholders when needed.

Keep discovery, assessment, approval, and remediation as separate phases when auditing public-release readiness.
