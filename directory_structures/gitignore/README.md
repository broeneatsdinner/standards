# gitignore

The canonical `.gitignore` baseline for new repositories, with small fragments per stack. "Ignore rules" in [docs/repo-organization.md](../../docs/repo-organization.md) explains the reasoning.

```text
gitignore/
├── baseline.gitignore    every repository: macOS clutter, secrets,
│                         generated directories, private/
├── python.gitignore      add for Python
├── node.gitignore        add for Node
└── check-paths.txt       paths bin/check-gitignore tests
```

## Start a .gitignore

From the new repository, join the baseline and the fragments it needs, then add the project's own entries in their own commented section:

```bash
kit=~/Documents/Git/standards/directory_structures/gitignore
cat "$kit/baseline.gitignore" "$kit/python.gitignore" > .gitignore
```

This replaces an existing `.gitignore`; merge by hand when there is one. Join the files with `cat` instead of pasting: the `Icon` pattern holds a literal carriage return, which copying from a terminal or web page can lose.

## Check it

```bash
~/Documents/Git/standards/bin/check-gitignore --stack python .
```

Leave out `--stack` for the baseline alone. When a pattern or fragment changes here, update `check-paths.txt` in the same change.
