# New Repository

Use this workflow when the operator asks to set up, start, create, or initialize a new repository, in any wording: "set up a new repo", "make this a repo", "start a repository for X".

The operator should be able to say only that. This prompt supplies the rest: what to check, what to ask, what to build, and where authority stops.

When the repository is for a tool that already lives in another repository ("move X into its own repo"), follow the same steps with the changes in "Moving an existing tool" at the end. `docs/repo-organization.md` says when a tool should move.

## Invocation instructions

From the directory that will become the repository:

```text
Set up a new repo.
```

With context the agent would otherwise ask for:

```text
Set up a new repo for <purpose>. Private remote on GitHub. Source material is in <folder>.
```

Without a local standards checkout, add:

```text
Follow prompts/new-repository.md from the standards repository.
```

## Outcome

A repository that answers the first question a reader has: where am I, and what matters here?

- git initialized on `main`
- `README.md`, `AGENTS.md`, `CLAUDE.md`, and `.gitignore`
- `docs/design.md` holding the plan, unless the project is small enough for a plan section in the README
- directories the plan will fill soon, each explaining itself
- a first commit
- a remote with the chosen visibility, an entry in the encrypted backup list, or both: the backup list covers a repository with no remote, and also one whose remote does not hold everything worth keeping (ignored private files, a local database)

## Authority boundaries

A request to set up a new repository authorizes:

- reading the target directory, the standards, and any source material the operator named
- creating files inside the target directory
- `git init` and the first commit, when the operator answered yes to committing
- creating a remote and pushing the first commit, at the visibility the operator chose in their answers
- when the repository needs encrypted backups and the operator has named the backup list: adding the entry, committing it in the backup tool's repository, and re-running that tool's installer (Step 5)

It does not authorize:

- public visibility unless the operator said public in so many words
- moving, renaming, or deleting source material outside the repository
- installing any other scheduled job, deploying Pages, or any other write to another repository
- writing to the standards repository, even when the new repository reveals a gap; propose the change instead

Moving an existing tool adds one authority, and only after the operator agreed to the tidy-up in their answers: removing the tool from the repository it came from and repointing what calls it (command links, shell functions, aliases), as separate commits in those repositories. Removed files go to the Trash before git records the removal.

## Step 1: Discovery

Read only. Do not ask anything until this is done; it removes questions.

1. Confirm the target with `pwd`. Note whether the directory is empty, and what is in it if not.
2. Check that the directory is not inside another git working tree (`git rev-parse --show-toplevel` from the parent). A repository nested in another one is almost never what the operator wants; ask before going ahead.
3. If a remote host is likely, check the name is free there (for GitHub: `gh repo view <owner>/<name>`).
4. Read `prompts/universal.md` and the standards cascade entries the repository will touch, per `prompts/project-initialization.md`. Do not start the clipboard handoff workflows unless the operator asks.
5. If the operator named source material (a folder of documents, an export, another repository), list it and skim enough to understand its shape. Do not modify it.
6. Look at one or two of the operator's existing repositories with the same stack or purpose, when they are easy to find, and match their conventions where the standards are silent.

## Step 2: Questions

Ask once, in a single message, and only what the request and discovery have not already answered. Give a recommended default for each question so the operator can accept them all at once. When a structured question tool is available, use it.

State inferences instead of asking about them: "Calling it `<name>` after the directory." The operator can correct a statement faster than they can answer a question.

1. **Name.** Default: the directory name. Lowercase with hyphens.
2. **Purpose.** One sentence: what it is and why it exists. This becomes the README opening and the remote description.
3. **Repository type.** Tool, standards, research / lab, or field manual (`docs/repo-taxonomy.md`). It sets how polished the repository must be and what the README emphasizes.
4. **Remote.** None, private, or public. Default: private.
    - None: the repository falls under `docs/git-repository-backups.md`.
    - Public: run the repository OPSEC workflow (`prompts/repository-opsec-01-initiate.md`) before the first push, and ask about a license.
5. **Sensitive content.** Will it hold personal records, identifiers, credentials, scans, or other private data? This shapes `.gitignore`, the rules in `AGENTS.md`, and whether a remote may hold the contents at all.
    - If any of it will stay git-ignored on purpose (a `private/` directory, a local database, files that must never be pushed), the remote does not hold it. The repository then needs encrypted backups (`docs/git-repository-backups.md`) even though it has a remote.
6. **Stack.** Language, runtime, and package manager, or documentation only. Default: what the operator's similar repositories use.
7. **Outside inputs.** Folders, exports, services, or other repositories the project reads from. Ask whether that material stays where it is (the repository links to it) or moves in.
8. **Extras.** Which of these apply, now or soon:
    - output people read (errors, prompts, notifications), which needs a `personality/` directory (`docs/personality-layer.md`)
    - GitHub Pages documentation (`prompts/add-github-pages.md`)
    - scheduled or background jobs
    - calendar entries, notifications, or other writes to outside systems
9. **First commit and push.** Default: yes, once the scaffold is reviewed.

If the operator's request is a long description of the project, many of these are already answered. Ask only the rest.

## Step 3: Scaffold

Build only what the project needs now or in its first milestone (`docs/repo-organization.md`). Do not add boilerplate that serves no purpose.

### README.md

Follow `docs/readme-guidelines.md`: name and one-sentence description, purpose, current status (say plainly when nothing works yet), where to start reading, and a map of the top-level layout. List planned directories that do not exist yet as planned.

### AGENTS.md and CLAUDE.md

`AGENTS.md` is the operating manual for AI agents, shared by every tool that reads it. Keep it short and specific to this repository:

- **Start here.** Point at `docs/design.md` and say to keep it current in the same change as any decision.
- **Project in one paragraph.** What it is, what the source of truth is, what is generated.
- **Ground rules.** What must never be committed, what must never be sent to outside services, what outside systems need the operator's OK before a write, which data is inferred versus stated, and the stack. If the repository will keep evidence or records drawn from it, point to `docs/evidence-and-records.md`.
- **Standards.** Point at the standards repository and name the few rules most likely to be missed.

`CLAUDE.md` contains one line, `@AGENTS.md`, so Claude Code loads the same instructions. Do not maintain two copies.

### .gitignore

Start from the baseline in `directory_structures/gitignore/`, plus the fragment for each stack; its README has the commands. Join the files with `cat`, because the baseline holds a literal carriage return that retyping loses. Add the project's own entries after them, in their own commented section.

When source material must stay outside the repository, add patterns that block it from being committed by accident, with a comment saying where it belongs instead. Keep those patterns narrow: where git matches without regard to case, a data pattern such as `VOL.*` also hides a source file such as `vol.ts` ("Ignore rules" in `docs/repo-organization.md`).

### docs/design.md

The plan, as a living document:

- **Goals.** What the repository must do, numbered.
- **Decisions.** Each with its reason, so a later reader can tell which are load-bearing. Storage format, stack, and boundaries with outside systems belong here.
- **Planned commands or components.** What will exist and what each does. Mark anything that writes to outside systems.
- **Milestones.** In build order. The first is usually small and concrete.
- **Open questions.** What the operator has not decided yet.

Put file formats and schemas in a separate reference document (`docs/data-model.md` or similar) once they are more than a few lines.

### Directories

git does not track empty directories. Create a directory only when the plan fills it soon, and give it a `README.md` saying what goes there, or a `.gitkeep` when its parent's README already explains it. Use the names in `docs/repo-organization.md`.

### Stack and code

Initialize the stack (for example `uv init`, `npm init`) only when the operator wants code written now. Otherwise, record the stack in `docs/design.md` and leave initialization to the first coding milestone.

When the repository will have output people read, either add `personality/` from `directory_structures/personality-layer/` now or make it the first step of the milestone that writes that output, and say which in `AGENTS.md`.

## Step 4: Validate

- Parse every structured file written (TOML, JSON, YAML).
- Check for trailing whitespace and, in scripts, the header and shebang rules.
- Run `bin/check-gitignore` from the standards repository on the new repository, with `--stack python` or `--stack node` when it uses those fragments. It must exit 0. It needs a git repository, so run `git init -b main` first if Step 5 has not.
- When `.gitignore` also blocks data that must never be committed, test it both ways with `git check-ignore --no-index`: the data names must be ignored, and likely source names must not be ("Ignore rules" in `docs/repo-organization.md`).
- Review `git status` before the first commit: only intended files, nothing sensitive, nothing that `.gitignore` should have caught.

## Step 5: Commit and remote

1. `git init -b main`.
2. First commit, following `docs/commit-standards.md`: subject `Initialize <name> repository`, with a short body saying what the scaffold contains and what it does not yet.
3. Remote, as chosen:
    - Private or public on GitHub: `gh repo create <name> --private|--public --source . --remote origin --description "<purpose>"`, then check the remote uses SSH before the first push. `gh` writes the remote in its configured git protocol, which can be HTTPS. If `git remote get-url origin` does not start with `git@github.com:`, run `git remote set-url origin git@github.com:<owner>/<name>.git`. Then `git push -u origin main`. Pushes go over SSH because an HTTPS remote needs a stored login: without one, a push from an agent or script fails when git asks for a username. For public, the OPSEC review comes first and the operator approves the push.
    - None: the repository goes on the operator's backup list (`docs/git-repository-backups.md`).
4. Backups. Add the repository to the backup list when it has no remote, or when it has one but keeps git-ignored content worth keeping (the answer to question 5). The backup job's files archive includes ignored files, which is the part the remote never sees. When the list lives outside the repository and the operator has not named it, show the line to add instead of writing it. After editing the list, install and verify the change as described in "Installing a list change" in `docs/git-repository-backups.md`: `bin/install --dry-run`, `bin/install`, then `bin/install --status`, from the backup tool's checkout. Commit the list change there as part of the same task. If the dry run shows unexpected changes, the job is not installed, loaded, and up to date afterwards, or the agent cannot run `zsh` or `launchctl`, stop and give the operator the exact commands to run instead. Problems with past runs do not block; report them as pre-existing.
5. Verify: the remote's visibility as reported by the host, the remote URL in SSH form (`git@github.com:<owner>/<name>.git` on GitHub), the branch tracking its upstream, the backup list entry when one applies, with the `bin/install --status` output showing the job installed, loaded, and up to date, and a clean `git status`.

## Step 6: Report

Tell the operator, briefly:

- what was created, by file, in one line each
- the remote URL and its visibility, and the backup status
- what was verified and what was not
- the first milestone and the open questions that block it
- any gap in the standards the repository exposed, as a proposal

Then stop. Do not start the first milestone in the same turn unless the operator asked for it.

## Moving an existing tool

Use these changes to the steps above when the new repository is for a tool that already lives in another repository, usually a collection of scripts. The goal: the tool arrives with its history, everything that called it still works, and the old location says where it went.

### Discovery additions

1. List the tool's commits and every path it has had. In the source repository, `git log --name-status -- <tool path>` shows its commits, and `git log --all --name-status -- '*<name>*'` finds earlier names and locations. Each old path must be kept in the filter below. (`git log --follow` follows renames, but only for a single file.)
2. List files that exist only for the tool, outside its own folder: vendored standards files, a `.standards-sync` manifest and `bin/sync-standards` shim, fixtures, ignore rules. They move with it unless something else in the source repository uses them.
3. List everything that calls the tool: links in the operator's command directory, shell functions and aliases, other scripts, scheduled jobs, and documentation that names its path.
4. Check that `git filter-repo` runs. A Homebrew install can break when the Python it was built for is removed; running the script with the current interpreter works (`python3 "$(command -v git-filter-repo)" ...`), and reinstalling the package fixes the command.

### Question additions

- **History.** Default: carry it across, so the new repository starts with the tool's own commits and dates. Commit hashes change; the source repository keeps its copy.
- **What stays behind.** Default: a short README in the tool's old folder saying where it moved. Use a compatibility launcher instead, a small script that runs the tool from its new location, when aliases, scripts, or jobs still call the old path.
- **Tidy-up.** Default: yes. Remove the tool and its files from the source repository and repoint its callers. This is the extra authority described above.
- **Tests.** If the tool has none, default: add them in a separate commit after the import.

### Steps instead of `git init`

1. Clone the source repository into the target directory and filter it to the tool's paths, moving its folder to the top level:

    ```text
    git clone --no-local <source-repo> <target>
    cd <target>
    git filter-repo --path <tool-dir>/ --path <other-file> --path-rename <tool-dir>/:
    ```

    `git filter-repo` refuses to run on anything but a fresh clone, and removes the `origin` remote so nothing is pushed back to the source by accident.

2. Check `git log` holds only the tool's commits, and the file list only its files.
3. Commit the scaffold from Step 3 on top, as `Adapt <name> for standalone repository`: `AGENTS.md`, `CLAUDE.md`, `.gitignore`, a README that says where the tool came from, and fixes for anything that assumed the old location (paths to vendored files, documentation naming the source repository).
4. Add tests, when agreed, in their own commit.
5. Create the remote and push, as in Step 5.
6. Repoint the callers found in discovery, and run the tool end to end from its new location, on test data, before touching the old copy.
7. In the source repository, move the tool's files to the Trash, leave the note or launcher, remove the files that existed only for the tool, and update its index. Commit as `Move <name> to its own repository`.
8. Report as in Step 6, adding the commits made in other repositories and the callers that were repointed.
