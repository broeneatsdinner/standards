# Repo Organization

This document defines repository organization standards.

## Philosophy

A repository should reveal its purpose quickly.

A reader should be able to open the repo, scan the top-level files and directories, and understand the project shape.

## Standard top-level files

Common top-level files:

```text
README.md
.gitignore
LICENSE
```

Use only what the project needs.

Do not add boilerplate files that do not serve a real purpose.

## Standard top-level directories

Common project directories:

```text
docs/       documentation
shell/        reusable code
bin/        user-facing commands
scripts/    internal helper scripts
examples/   example usage
assets/     visual/static/reference assets
tests/      tests
data/       input data
output/     generated output
logs/       runtime logs
tmp/        temporary files
config/     configuration
prompts/    AI assistant prompts and instructions
directory_structures/  reusable starting structures
```

Do not require or introduce `_` directories as a default project-structure
convention. Prefer clear, meaningful top-level directories until repeated
project needs prove that an additional support namespace would reduce ambiguity
instead of adding cleverness.

## Public repositories

Public repositories should be especially clear.

They should explain:

- what the project is
- why it exists
- what problem it solves
- how it is organized
- how to run or use it
- what is intentionally excluded

A public repo is both a tool and a portfolio artifact.

## Private or local repositories

Private repositories can be more operational, but they should still be navigable.

Future me is also a user.

## When a tool gets its own repository

Small tools often start inside a collection repository: a folder of helper scripts, dotfiles, or experiments. That is the right place for a single script that one table row in the collection's README can describe.

Move a tool into its own repository when any of these is true:

- It has tests of its own, or needs them.
- It has more than one source file working together, such as an entrypoint and an engine.
- It carries files only it uses: vendored standards files, a sync manifest, fixtures, or other dependencies.
- It needs rules of its own for AI agents, such as data that must never be read or commands that must never run against real data.
- Its documentation has outgrown a row in the collection's index: usage, behavior on failure, exit statuses, maintenance notes.
- The collection's location does not suit it, for example a synced folder where its build or cache byproducts cause trouble.

Keep it in the collection when it is one file, has no tests, and needs nothing the collection does not already provide.

Rule of thumb: if a tool needs its own tests or its own rules, it needs its own repository.

To move it, follow "Moving an existing tool" in `prompts/new-repository.md`. It carries the tool's history across, repoints everything that calls the tool, and leaves a note where the tool used to be.

## README standards

A README should usually include:

```text
project name
short description
purpose
usage
directory structure
notes or philosophy
```

For small helper repositories, keep the README direct.

For public portfolio repositories, include enough context to show how the project reflects the work.

## Directory structure documentation

If a repo has an intentional structure, document it.

Example:

```text
project-name/
├── README.md
├── bin/
├── shell/
├── docs/
└── examples/
```

Then explain what each directory means.

## Naming

Use clear lowercase names for directories unless the ecosystem has a strong convention otherwise.

README.md is the intentional conventional exception for Markdown filenames.

All other Markdown files should use lowercase filenames with a lowercase `.md` extension.

Good:

```text
README.md
shell-style.md
differentiator.md
```

Bad:

```text
DIFFERENTIATOR.MD
Differentiator.md
differentiator.MD
```

Prefer:

```text
docs/
scripts/
examples/
```

Avoid unclear names:

```text
misc/
stuff/
old/
new/
```

If an archive or legacy directory is needed, make its purpose explicit.

Examples:

```text
archive/
legacy/
reference/
```

## Generated files

Generated files should be separated from source files.

Use directories such as:

```text
output/
logs/
tmp/
```

Generated files should usually be ignored unless they are meaningful artifacts.

## Ignore rules

`.gitignore` patterns that keep data out of a repository (third-party files, proprietary formats, private records) are safety rules. Write them narrowly and test them, because a pattern can fail in two directions: it can let a forbidden file through, or it can silently hide a source file that should have been committed.

### Start from the baseline

Build a new `.gitignore` from `directory_structures/gitignore/`: `baseline.gitignore` for every repository, plus the fragment for each stack it uses (`python.gitignore`, `node.gitignore`). Its README has the commands. Put the project's own entries after them, in their own commented section. Change shared patterns in the baseline, not in one repository's copy.

### Case sensitivity depends on the filesystem and on git's configuration

Whether `VOL.*` matches `vol.ts` is not a property of the pattern alone:

- When git creates or clones a repository, it probes the filesystem. On a case-insensitive filesystem it sets `core.ignorecase = true` in the repository's config; on a case-sensitive one it leaves it `false`.
- With `core.ignorecase = true`, git matches ignore patterns without regard to case. With `false`, matching is exact.
- The default APFS volume on macOS is case-insensitive, so repositories created there usually get `true`. APFS can also be formatted case-sensitive, most Linux filesystems are case-sensitive, and NTFS on Windows is usually case-insensitive. The setting lives in each repository's config, so clones of the same repository can behave differently on different machines.

Check the setting with `git config core.ignorecase`. Write patterns that behave correctly under both values.

### Broad data patterns hide source files

A pattern written for a data file can match a source file named after it. For example, a game format stores resources in files named `VOL.0`, `VOL.1`, and so on. The pattern `VOL.*` blocks them, but with `core.ignorecase = true` it also matches `vol.ts`, `vol.test.ts`, and any other file named `vol.<anything>`. The source file is never staged, `git status` shows nothing wrong, and the gap is found only when a clone elsewhere fails to build.

The same happens with `Icon?`, a common pattern for the macOS custom-icon file, whose name is `Icon` plus a carriage return. The `?` matches any character, so the pattern hides `Icons`, and `icons/` too when git ignores case. The baseline puts a literal carriage return in brackets instead.

Pin data patterns to what the data actually looks like:

- Match the real name shape: `VOL.[0-9]*`, not `VOL.*`.
- Use exact names where the data has fixed names: `WORDS.TOK`, `RESOURCE.MAP`.
- Prefer ignoring a whole data directory (`private/`) over many filename patterns, and keep filename patterns as a backstop for data that strays outside it.
- When a pattern must stay broad, say in a comment what else it matches.

### Test both directions with git check-ignore

`bin/check-gitignore` runs the standard test: paths that must be ignored and likely source paths that must not be, under both `core.ignorecase` values. The paths are in `directory_structures/gitignore/check-paths.txt`. It exits non-zero when any path gets the wrong answer:

```text
bin/check-gitignore --stack python <repo>
```

It counts only rules in the repository's own `.gitignore` files. A rule in a personal global ignore file (`core.excludesFile`) or `.git/info/exclude` can hide a gap that every other clone would have.

The script does not know a project's own data patterns. Test those by hand:

`git check-ignore` reports which paths are ignored. With `--no-index` it tests the patterns even for paths that are already tracked, paths need not exist, and `-v` names the rule that matched:

```text
git check-ignore --no-index -v VOL.0 VOL.12 WORDS.TOK private/x
git check-ignore --no-index src/vol.ts src/resource.ts tests/vol.test.ts
```

The first command must list every path. The second must print nothing (exit status 1). Test the names the data format really uses, and the source names the project is likely to use, especially names taken from the data format. To see how the rules behave under the other case setting, add `-c core.ignorecase=false` or `-c core.ignorecase=true` after `git`.

Run these checks when the ignore rules are written or changed, and before the first commit of a repository that must never hold certain data.

## Rule of thumb

A repository should answer the first question immediately:

```text
Where am I, and what matters here?
```

## Repository description

Every public repository should have a GitHub repository description.

The description should be one short sentence that explains what the repo is and why it exists.

It should be specific enough to orient a visitor before they open the README.

Good descriptions are:

- short
- specific
- plain-language
- project-focused
- useful without additional context

Avoid descriptions that are vague, cute, empty, or overly broad.

Good:

```text
Public standards, reusable shell components, prompt guidance, and operator-style conventions for my tools, dotfiles, automation workflows, and project ecosystems.
```

Avoid:

```text
My stuff
Misc tools
Personal repo
Experiments
```
