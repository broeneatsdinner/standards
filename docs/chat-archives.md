# Chat archives and reading PDFs

An exported conversation has two different jobs: preserve what was said and make it comfortable to read later. Keep the original export as evidence. Create the PDF as a separate reading edition, with its provenance and limits visible.

This standard applies to LLM conversations supplied as Markdown or obtained from a provider export. It does not grant access to another account, authorize publication, or establish that an assistant's claims about completed actions are true.

[Evidence and records](evidence-and-records.md) has the general rules for source material; this page adds the ones specific to conversations.

## Archive the source first

1. Identify the conversation and the intended archive repository. Personal material belongs in an appropriate private archive, not in this public standards repository.
2. Prefer a provider-issued export for comparison. A third-party exporter or copied Markdown can be a useful provisional source. Record which method produced the file and when it was captured.
3. Check the available beginning and end, message counts, duplicates, failed attempts, branches, attachments, and links. Follow every available continuation cursor. A reader returning no more pages does not prove that its bounded view contains the whole original conversation.
4. Copy the supplied file without changing its bytes. Give the archived copy a stable lowercase filename, record the original filename, and calculate its SHA-256 before and after filing. Preserve intentional Markdown whitespace and exporter quirks.
5. Write a brief archive note describing the source, comparison performed, gaps, and attachment availability. Keep recollection, interpretation, editorial changes, and later correspondence separate from the primary source.

Never reconstruct missing messages, remove repeated prompts, invent missing responses, sort ambiguous timestamps, clean up wording, or silently normalize the original. Preserve the exported order. Record timestamps and timezone information as supplied; do not infer a timezone from the machine doing the conversion.

An export containing a coherent narrative is not automatically complete. Neither matching message counts nor a checksum verifies the provider's entire record. A checksum establishes which exact file was preserved. Source verification requires comparison with the original record, including any known attachment or branch limits. Hidden instructions or unavailable branches must not be claimed as archived.

## Suggested archive layout

Adapt the enclosing path to the destination repository's existing structure. A dated personal archive entry can use:

```text
entries/yyyy/yyyy-mm-dd-topic/
    README.md
    primary/
        chat/
            conversation-export.md
    output/
        pdf/
            conversation-technical.pdf
            conversation-technical.render.json
            conversation-reader.pdf
            conversation-reader.render.json
```

The README records provenance and provides the reading link. The Markdown remains the immutable source. The PDFs and per-edition render reports are derivatives. Preserve a later official export as another primary source; do not overwrite the provisional export with it.

Only create directories that have a purpose. If the archive repository has no remote, apply [repository backup guidance](git-repository-backups.md). For byte-preserved primary sources, use an appropriate `.gitattributes` rule such as `entries/**/primary/** -text` to prevent line-ending conversion. Review all proposed files before committing; storing an archive privately and publishing it are separate decisions.

## Routine typography

The routine file-based reading edition uses the Nothing Sans reading setting: Light body copy at 13 pt with 1.46 leading, Book labels, SemiBold emphasis, a short Bold cover title, zero letter spacing, US Letter pages, and quiet running headings and page numbers. Code uses JetBrains Mono. See [Nothing Sans](nothing-sans.md) and [typefaces](typefaces.md) for the settings and licensing boundary.

This is the selected archive-reading profile. The existing system-font chat component fixtures and document typography remain available for their established purposes; this workflow does not silently restyle them.

Nothing Sans files are supplied locally by the license holder, remain ignored, and are never committed as standalone files. The PDF embeds subsets only for authorized use. Do not embed San Francisco in PDFs. The converter isolates its font configuration and rejects unexpected substitutions. Source characters absent from the configured fonts stop conversion rather than being replaced. Supply a locally available, appropriately licensed emoji font with `--emoji-font` when needed. In the tool checkout, a local Noto Emoji font is also discovered at `.local/chat-pdf/noto-emoji.ttf`; keep its OFL license beside it. No font is downloaded during rendering.

Reader tables follow the branded reading setting: Book small text with tabular figures, a 3 px header divider (2.25 pt in PDF), 1 px row dividers (0.75 pt), no rule after the final row, and no header fill. The first body row gets 2 pt of additional top padding below the heavy header divider. Cell bottom padding includes the 0.192 em Nothing Sans optical correction. See [Nothing Sans](nothing-sans.md) and [photo-site table rules](photo-sites.md#page-design).

Reader lists use the surrounding Light copy at 13 pt/1.46. Keep native markers outside a hanging indent, with 6 pt of added padding between marker and text, 8 pt between items, and 14 pt after the list. Continuation lines align with the item text; nested lists remain indented. These PDF spacing values belong to the archive reading profile and do not restyle other typography systems.

## Converter ownership and installation

`chat-pdf-convert` is a standalone Tool Repository. It owns the executable launcher, rendering implementation, runtime stylesheet, dependencies, fixtures, tests, and installation instructions. This standards repository owns the archive procedure and typography policy; it does not carry a second converter implementation.

Install the tool's dependencies and locally licensed fonts according to its README, then expose its launcher through a symlink in an existing command directory on `PATH`. Keep machine-local symlink targets and private paths out of public standards. The launcher uses the tool checkout's own environment and keeps the caller's working directory unchanged.

## Render a supplied Markdown file

From the directory containing the source:

```sh
chat-pdf-convert conversation.md
```

This creates `conversation-technical.pdf`, `conversation-reader.pdf`, and a `.render.json` report for each beside the input. `--output output/reading.pdf` chooses a base; edition suffixes are added automatically. Use `--edition technical` or `--edition reader` when only one is wanted. Automatic format detection recognizes parsed level-two `Prompt:` / `Response:` exporter headings; otherwise it renders the whole document without inferred roles. The inferred choice is printed and recorded in the report. Headings inside fenced code remain code. Use an explicit format when automatic recognition would be ambiguous:

```sh
chat-pdf-convert conversation.md --format exporter
chat-pdf-convert conversation.md --format markdown
chat-pdf-convert conversation.md --output output/reading.pdf
```

The technical edition retains role labels and per-message timestamp/model headers. The reader uses configurable display names and omits recognized timestamp/model header paragraphs. Conversation prose, body dates, and prose-link destinations remain. Bare-domain reader link labels may use the search text already present in the source URL or a title retrieved from destination metadata; dates and targets stay unchanged. Search links remain searches. Record label changes and lookup methods, keep unresolved labels rather than inventing names, and allow title lookups to be disabled with `--no-link-titles`. The reader omits the repeated export title and account label, moves recognized source dates and the export timestamp to the cover, and adds actual user/assistant message counts. Raw source date values and editorial changes are recorded in its report; unknown preamble content stays visible. No source timezone is inferred. Keep personal display settings in the tool's ignored local configuration, never in public standards.

The reader may add an editorial subtitle drawn from bounded conversation excerpts using an available on-device model. No cloud fallback is part of the routine. Cached suggestions remain private local derivatives. When generation is unavailable the tool reports a title-based fallback. Review generated wording for accuracy and emphasis, use `--byline TEXT` to supply a chosen subtitle, or `--no-byline` to omit it. Subtitle text and generation method belong in the render report; generated cover text must never be confused with transcript text.

The source is unchanged. Existing PDFs and reports are refused unless `--force` is supplied for a deliberate replacement of derivatives. Other provider export formats, provider JSON imports, automatic conversation extraction, and branch reconciliation remain outside the converter's current scope.

The source status defaults to `unverified`. Use `--source-status partial` for a known partial source. `--source-status compared` requires a `--comparison-note` describing the evidence and remaining limits. This is an operator-reported source status, not a verification that the renderer performs or a claim that every provider message exists in the source.

The converter:

- Reads the source without modifying it, disables Markdown smart-punctuation rewriting, and treats raw HTML and TeX as source text rather than executable content.
- Keeps message prose and Markdown structure in exported order. The technical edition retains timestamp/model headers and original link labels. Reader metadata moves, display names, image-caption omissions, and descriptive link labels are recorded editorial treatments. Cover notes and subtitles belong to the derivative.
- Keeps technical images as linked descriptions. Reader images are embedded at the left when available, with no visible caption/link row. The image itself links to its surrounding destination or original source. Original image URLs stay in the report and unchanged Markdown. The tool retrieves bounded public image URLs or relative raster files inside the source folder, decodes supported rasters, and caches private derivative PNGs locally. Missing or unsupported images retain descriptions and links. Use `--no-images` to avoid retrieval. The PDF renderer itself loads only configured fonts and prepared raster bytes; active image formats and arbitrary resources are disabled.
- Replaces supported image-group components with descriptive notices containing their exported queries. Unsupported characters or components that cannot be rendered faithfully require review; do not invent replacements.
- Keeps HTTP, HTTPS, mailto links, and internal anchor and footnote jumps clickable. Other targets, including relative filesystem links and active-content schemes, become visibly inactive descriptions. These links do not resolve local paths or execute active content. Reader image assets have a separate bounded retrieval policy; original URLs remain in the unchanged source.
- Checks extracted PDF text in order, link destinations, page bounds, source SHA-256, and embedded fonts for all selected editions before installing any output.
- Writes a `.render.json` report beside the PDF with message counts when available, transformation counts, source and PDF hashes, dependency and stylesheet versions, font hashes, and check results. It records visual review as pending.

The report deliberately omits absolute source and font paths. The PDF and report still contain source-derived titles, filenames, text, and link destinations; they are not automatically sanitized public artifacts.

## Review the actual PDF

Use the standalone tool's synthetic component fixture when changing its renderer or stylesheet. Keep private transcripts out of tracked fixtures and test logs.

With the local fonts and dependencies available, run the preservation and failure-boundary checks from the converter checkout:

```sh
.venv/bin/python -m unittest discover -s tests -p test_chat_pdf.py -v
```

Inspect the generated PDF, not just HTML or extracted text:

```sh
pdfinfo /path/to/conversation-reader.pdf
pdffonts /path/to/conversation-reader.pdf
pdftoppm -scale-to 1200 -png /path/to/conversation-reader.pdf /path/to/private-review/page
```

Create the private review directory first. Review both editions and any generated subtitle. Review every page, using contact sheets for long transcripts and full-size pages for small text or suspected defects. Check speaker transitions, headings near page ends, paragraph flow, tables, code, long URLs, emphasis, images and captions, glyphs, page numbering, and the beginning and final source passage. Open representative links. Re-render after any layout change and repeat the affected review. Test-print at 100% when a physical print edition is intended.

Automated text extraction can miss visual defects; bounds checks cannot establish readable spacing. Text comparison normalizes whitespace, Unicode compatibility forms, nonprinting variation selectors, and format controls; it does not prove the visual appearance of a glyph. Passing the renderer's checks is not visual approval. Record visual-review completion and limitations in the entry README without rewriting the automatically generated report's checks.

## Public reuse and completion

Public standards contain the generic method, converter, and synthetic examples. Real conversations, account exports, email addresses, personal names, private repository names, signed attachment URLs, review screenshots, and source-specific manifests stay in the appropriate private archive.

For an intentionally public derivative, create a separate reviewed copy. Review visible content, hyperlinks, PDF metadata, attachments, local paths, and git history under the [OPSEC audit](../prompts/repository-opsec-02-audit.md) and [media asset workflow](media-asset-workflow.md). Metadata stripping alone does not sanitize a transcript or its link annotations. Do not redact or overwrite the only primary source as a publication step.

A completion report states where the unchanged source was filed, where the reading PDF and report are, what checks and visual review passed, whether comparison with the full original remains pending, and the actual commit/push state when relevant. Never call a complete-conversation export finished solely because a PDF was produced.
