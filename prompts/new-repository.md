# New Repository

Use this workflow when the operator asks to set up, start, create, or initialize a new repository, in any wording: "set up a new repo", "make this a repo", "start a repository for X".

The operator should be able to say only that. This prompt supplies the rest: what to check, what to ask, what to build, and where authority stops.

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

It does not authorize:

- public visibility unless the operator said public in so many words
- moving, renaming, or deleting source material outside the repository
- installing scheduled jobs, deploying Pages, or writing to other repositories
- writing to the standards repository, even when the new repository reveals a gap; propose the change instead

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
- **Ground rules.** What must never be committed, what must never be sent to outside services, what outside systems need the operator's OK before a write, which data is inferred versus stated, and the stack.
- **Standards.** Point at the standards repository and name the few rules most likely to be missed.

`CLAUDE.md` contains one line, `@AGENTS.md`, so Claude Code loads the same instructions. Do not maintain two copies.

### .gitignore

Start from the operating system's clutter (`.DS_Store` and friends), secrets (`.env`), the stack's byproducts (virtual environments, caches, build output), and generated directories (`build/`, `output/`, `tmp/`, `logs/`). When source material must stay outside the repository, add patterns that block it from being committed by accident, with a comment saying where it belongs instead.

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
- Review `git status` before the first commit: only intended files, nothing sensitive, nothing that `.gitignore` should have caught.

## Step 5: Commit and remote

1. `git init -b main`.
2. First commit, following `docs/commit-standards.md`: subject `Initialize <name> repository`, with a short body saying what the scaffold contains and what it does not yet.
3. Remote, as chosen:
    - Private or public on GitHub: `gh repo create <name> --private|--public --source . --remote origin --description "<purpose>"`, then check the remote uses SSH before the first push. `gh` writes the remote in its configured git protocol, which can be HTTPS. If `git remote get-url origin` does not start with `git@github.com:`, run `git remote set-url origin git@github.com:<owner>/<name>.git`. Then `git push -u origin main`. Pushes go over SSH because an HTTPS remote needs a stored login: without one, a push from an agent or script fails when git asks for a username. For public, the OPSEC review comes first and the operator approves the push.
    - None: the repository goes on the operator's backup list (`docs/git-repository-backups.md`).
4. Backups. Add the repository to the backup list when it has no remote, or when it has one but keeps git-ignored content worth keeping (the answer to question 5). The backup job's files archive includes ignored files, which is the part the remote never sees. When the list lives outside the repository and the operator has not named it, show the line to add instead of writing it.
5. Verify: the remote's visibility as reported by the host, the remote URL in SSH form (`git@github.com:<owner>/<name>.git` on GitHub), the branch tracking its upstream, the backup list entry when one applies, and a clean `git status`.

## Step 6: Report

Tell the operator, briefly:

- what was created, by file, in one line each
- the remote URL and its visibility, and the backup status
- what was verified and what was not
- the first milestone and the open questions that block it
- any gap in the standards the repository exposed, as a proposal

Then stop. Do not start the first milestone in the same turn unless the operator asked for it.
