# Photo site starter kit

The shared files of a photo site, as described in [docs/photo-sites.md](../../docs/photo-sites.md): a static site generated from a repository's photos and captions, viewed locally with `scripts/site/serve.py` and published with `bin/deploy`.

```text
photo-site/
├── bin/deploy                    build, show changes, ask, upload
├── gitignore                     append to the .gitignore baseline
├── photos/captions.csv           example captions; add photos in folders
├── scripts/
│   ├── check-no-fonts.sh
│   ├── sync-fonts.sh
│   └── site/
│       ├── build.py              the starting builder; extend per site
│       ├── build-deploy.sh
│       ├── hand_edits.py         keeps hand edits to the generated pages
│       └── serve.py
└── site/assets/
    ├── css/                      base.css, gallery.css, typography.css,
    │                             typography-site.css, intro.css (optional)
    └── js/                       viewer.js, theme.js, jump.js, intro.js
                                  (optional)
```

## Start a new site

1. Copy the kit into the repository root. Build `.gitignore` from the [baseline](../gitignore/README.md), the Python fragment, and the kit's `gitignore` (or merge them into an existing one), then remove the copied `gitignore`:

    ```sh
    kits=~/Documents/Git/standards/directory_structures
    cat "$kits/gitignore/baseline.gitignore" "$kits/gitignore/python.gitignore" "$kits/photo-site/gitignore" > .gitignore
    ~/Documents/Git/standards/bin/check-gitignore --stack python .
    ```

2. Set the per-site values:
    - `bin/deploy`: the deploy constants (`SUBDIR`, `HOST`, `WEB_ROOT`, `SITE_URL`). The values here are placeholders.
    - `scripts/site/serve.py`: `DEFAULT_PORT`, different from the other sites you run locally.
    - `site/assets/css/typography-site.css`: the headline size and any type rules for the site's own classes.
    - `scripts/site/build.py`: `TITLE`, `KICKER`, `LEAD`, `PUBLIC_BASE` (`/<SUBDIR>/`), and optionally `PHOTO_ORDER` and `SECTION_SLUGS`.
3. Add photos in one folder per section under `photos/`, and a row for each in `photos/captions.csv` (a row ending in `/` captions the folder). Delete the example rows.
4. Copy the fonts in and view the site:

    ```sh
    scripts/sync-fonts.sh
    timeout 2h scripts/site/serve.py
    ```

5. Edit the text either way: in `photos/captions.csv`, or straight in the generated `site/index.html`, which the next build writes back to the captions ([docs/photo-sites.md](../../docs/photo-sites.md#editing-a-page-by-hand)).
6. Publish when ready: `bin/deploy --dry-run` shows what would be uploaded; `bin/deploy` asks before uploading. After the first deploy, run the live checks in [docs/photo-sites.md](../../docs/photo-sites.md#publishing).

## The Nothing intro (optional)

`intro.js` and `intro.css` show the Nothing rings and wordmark over the home page ([docs/photo-sites.md](../../docs/photo-sites.md#the-nothing-intro)). They are for Nothing LLC and Howblue Ltd sites; another site can delete both files. The kit's `build.py` does not link them. To turn the intro on, add two lines to `HEAD` in the site's `build.py`:

```html
<link rel="stylesheet" href="/assets/css/intro.css">
<script src="/assets/js/intro.js"></script>
```

The stylesheet goes after `typography-site.css`. The script goes just before `viewer.js`, without `defer`: it hides the page before first paint.

## Keeping sites aligned

Every file here except `build.py` and `typography-site.css` is shared; a site may add rules for its own sections to `gallery.css`. Sites keep the shared files identical apart from the marked constants (`bin/deploy`'s deploy constants and `serve.py`'s `DEFAULT_PORT`). When one site improves a shared file, copy the change back here and to the other sites in the same pass.

`site/assets/css/typography.css` is [`assets/typefaces/nothing-sans.css`](../../assets/typefaces/nothing-sans.css) with its `url()` paths pointing at `../typefaces/`, identical in every site. When the canonical file changes, regenerate it the same way and copy it to each site. A site's own type rules (headline size, its own classes) go in `site/assets/css/typography-site.css`, which `build.py` loads right after it.

The fonts are not part of the kit and are never committed in a site repository; `scripts/sync-fonts.sh` copies them from a local checkout of the standards repository, where they are git-ignored too.
