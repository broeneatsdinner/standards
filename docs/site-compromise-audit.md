# Site Compromise Audit

How to check a web server's folders for injected code and web shells, study what is found without running it, and clean it without losing the evidence.

## Why this exists

Old sites on shared hosting were broken into constantly in the late 2000s, mostly by kits that logged in over FTP with stolen passwords and appended a hidden iframe or an obfuscated script to every index page they could find. Many of those injections are still being served. Their payload domains have often lapsed, which makes them more dangerous, not less: anyone who registers the domain again inherits every visitor of every injected page.

The first case this method came from is the reason for its central rule. A folder was scanned for one obfuscated script, 153 files were cleaned, and the folder was reported clean. A wider scan the same day found two more injections in 147 other files, written by different kits in the two weeks before. **Never trust a single signature.** Start from an inventory of what the pages load, and let the signatures follow from it.

## When to run it

- Before archiving or reviving an old site.
- When taking over a server, hosting account or client site.
- On any server that still serves code older than its last security review.
- After one compromise is found anywhere on a server: the same access usually reached more than one folder.

## Boundaries

This is an operational audit in the sense of `docs/operational-audits.md`: report-only until the operator approves a cleanup.

- **Read-only on the server.** The scan uses `find`, `grep` and `sha256sum`. Copying files down for study is fine; changing, moving or deleting anything on the server is remediation and needs the operator's explicit approval.
- **Never run a payload.** Decode with Python (`bytes.fromhex`, `base64.b64decode`, `urllib.parse.unquote`), never with a browser, `node` or `eval`. A web shell is checked for reachability with a plain GET and no parameters, never by posting to it.
- **Defang every URL** you write down: `hxxp://`, `hxxps://`. Notes get pasted, previewed and indexed.
- **Respect hidden paths.** If the operator keeps folders that must never be named (in this setup, by SHA-256 of the name), filter scan output through that list and report hidden matches as counts. Triage them by content hash against known files, not by name.
- **Keep the evidence.** Archive the as-found files before any cleanup, and tag that state. [Evidence and records](evidence-and-records.md) has the general rules.

## The method

### 1. Inventory what the pages load

List every external host that any `<iframe>` or `<script src>` points to, across every served folder, with a count and the folders it appears in. Escaped quotes (`src=\"…\"`) matter: injections inside PHP strings use them.

```
grep -rIoE "<(iframe|script)[^>]*src=\\\\?[\"']?https?://[^/\"' >\\\\]+" /path/to/sites
```

Review the result by eye. Analytics, CDNs, maps, video and social embeds are expected. Anything else needs a reason: an unfamiliar domain, a `.cn` or `.ru` host on an English-language site, a port such as `:8080`, a query string such as `?click=`, or a host that appears only in one old folder. This one step found all three injections in the first case.

### 2. Grep for payload shapes

Each pattern below has a known false-positive profile; the triage step decides.

| Indicator | Pattern (extended regex) | Usual false positives |
|---|---|---|
| Hidden iframe | `<iframe[^>]*(width=["']?[01]["' >]\|height=["']?[01]["' >]\|display: *none\|visibility: *hidden)` | jQuery and blockUI internals, `marginheight="0"` in map embeds, editor dialogs |
| Script writing script | `(eval\|document\.write)\s*\(\s*unescape\s*\(` | the old Google Analytics loader, email obfuscators |
| Hex payload | `document\.write\([a-zA-Z0-9_]+\('[0-9A-Fa-f]{200,}'\)\)` | rare |
| Char-code payload | `String\.fromCharCode\(([0-9]{2,3},){40,}` | rare |
| Packed script | `eval\(function\(p,a,c,k,e,(d\|r)\)` | minified libraries |
| PHP eval of decoded data | `eval\s*\(\s*(base64_decode\|gzinflate\|gzuncompress\|str_rot13\|strrev\|rawurldecode)\s*\(` | some licence-check code |
| PHP running request input | `(system\|exec\|shell_exec\|passthru\|popen\|proc_open\|assert\|eval)\s*\(\s*@?\$_(GET\|POST\|REQUEST\|COOKIE)` | almost none |
| Known shell names | `FilesMan\|c99shell\|r57shell\|WSO [0-9]\|b374k\|\$auth_pass\s*=` | access statistics that record a probe |
| Long base64 literal | `["'][A-Za-z0-9+/]{2000,}={0,2}["']` | ASP.NET `__VIEWSTATE` in saved pages, embedded images |
| `/e` regex modifier | `preg_replace\s*\(\s*["'][^"']*/e["']` | old phpList and mailer libraries |
| Prepend or append | `auto_(prepend\|append)_file` in `.htaccess` or `php.ini` | rare |
| Search-engine cloaking | `HTTP_REFERER.*(google\|yahoo\|bing)` in `.htaccess` | rare |

Also list:

- **PHP files in upload and image folders** (`uploads/`, `images/`, `img/`, `files/`, `media/`). Real images do not need code beside them; both web shells in the first case sat in an `images/` folder, named `image.php` and `gifimg.php`.
- **Code changed recently**, for example `find … -mtime -120`, and match every change to a deploy the operator recognises.
- **Statistics and logs** for requests to shell names. A hit there is a lead, not a finding: scanners probe for shells and forge referrers.

Run the greps with `grep -rIl` and `--include` for `*.php`, `*.inc`, `*.phtml`, `*.htm*`, `*.js` and `.htaccess`. Use the system grep (`/usr/bin/grep`) when an alias such as ugrep might skip git-ignored folders.

### 3. Decode statically

For each suspicious block, decode the payload into text and defang it:

```
python3 -I -c '
import re, sys
data = open(sys.argv[1], "rb").read()
for h in re.findall(rb"\x27([0-9A-F]{40,})\x27", data):
	text = bytes.fromhex(h.decode()).decode("latin-1")
	print(re.sub(r"https?://", "hxxp://", text))
' path/to/file
```

Use `base64.b64decode` for PHP shells and `urllib.parse.unquote` for `unescape` strings. Record what the decoded code does in one sentence, for example "writes a hidden iframe to an exploit kit" or "runs any PHP posted in the field `e`".

### 4. Check reachability

For each live finding, establish whether it is served:

- Which web-server configuration serves the folder, and is the file inside a document root?
- A plain GET with no parameters: compare status and size with the server's own 404 page. A web shell that hides may answer "404 Not Found" itself, with a different size.
- Is the payload domain registered? A lapsed domain is a standing risk; note the date you checked.

### 5. Build the timeline

Modification times of injected files cluster tightly: a kit writes dozens of files in minutes. For each cluster record the first and last time, the payload host, how many files, and which folders.

- **Waves.** Different hosts or shapes in different clusters are different waves. In the first case three waves hit disjoint sets of files over two weeks.
- **Manual cleanups.** Files changed shortly after a wave that carry no payload often show someone cleaning by hand. Read them: they explain what the site's owner noticed, and what they missed.
- **Copies.** A `.bak` or a duplicated folder can carry an injection forward in time; date it by its own content, not its modification time.

### 6. Prove which bytes are injected

A cleanup must remove the payload and nothing else. Evidence, strongest first:

- **A clean twin.** The same file in a duplicated folder, a stock copy of the library, or an older backup. Remove the payload tag from both and diff what remains; the rest of the difference is the kit's wrapper.
- **A foreign byte.** Kits running on Windows bring `\r\n` into files that otherwise use `\n`. When a CR occurs nowhere else in the file, any CR-bearing wrapper around the payload is provably injected.
- **The insertion point.** After `<body>`, before `?>`, or at the end of the file, with the kit's own quoting (`echo "…";` with escaped quotes inside PHP).

Remove only what the evidence proves. Blank lines the kit may have added can stay; say so in the notes.

## Cleanup

Cleanup is remediation. Present the findings and the plan, and act only on the operator's approval.

1. **Archive first.** Copy the folder, verify every file by SHA-256, and commit and tag the as-found state (`injected`). Keep as-found copies of injected files that sit in git-ignored folders.
2. **Write a static cleaner** that matches each wave's exact block and removes it, keeping each file's modification time. Run it on a scratch copy first.
3. **Record each file's hash** as found and as cleaned, in a table with one row per injected block.
4. **Check the server before writing.** Every affected file on the server must still match its as-found hash. Stop if any differs.
5. **Upload only the affected files**, keeping times and modes: `rsync -tp --files-from=list.txt ./ host:/path/`.
6. **Verify after.** Every server file matches its cleaned hash; every detector, including the host inventory, finds nothing; the important pages still load; the archive and the server match.
7. **Tag the cleaned state** (`all-injections-removed`), and keep any intermediate state that was published.

Dormant findings outside a document root, such as a web shell in an old backup copy, can be kept for study; record where they are and why they are not reachable, and let the operator decide.

## Recording findings

- In the archive's README: what was found, when it was written, what it did, whether it was served, and when it was cleaned.
- In a study folder: the decoded payloads (defanged), the timeline, the evidence for each removed byte, and the per-block table. A static scan-decode-strip tool belongs beside it.
- In the operator's handoff: open decisions, such as dormant shells, abandoned software that is no longer exploitable as it stands, or a lead that the logs can no longer confirm.

Name evidence boundaries every time: "most likely", "cannot be shown from the files", "the raw logs are gone".
