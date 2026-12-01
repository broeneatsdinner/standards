# Typefaces

This document defines the working typeface system for visual identity, documentation, spreadsheets, field manuals, and standards artifacts.

## Purpose

Typography should support the work instead of decorating it.

The system should feel:

- restrained
- operator-focused
- warm but precise
- editorial without becoming precious
- useful in documents, tables, spreadsheets, and field-manual-style artifacts

## Typeface reference set

| Typeface | Role | Character |
| --- | --- | --- |
| `Tiempos Text` | Core serif | Editorial, literary, serious, warm |
| `Söhne` | Core sans-serif | Modern, precise, operator-focused, quietly technical |
| `AGaramondPro-Regular` | Snow Peak reference serif | Heritage, elegant, catalog/lifestyle |
| `Proxima` | Snow Peak reference sans-serif | Warm, clean, commercial, useful for product tables and gear ledgers |

## Owned brand typeface

`Nothing Sans` is the brand typeface of Nothing LLC and Howblue Ltd, which hold its license, and the license holder's canonical typeface for personal work too; its files are in `assets/typefaces/`. It is at its best set the way [noth-ing.com/about](https://noth-ing.com/about/) sets it: Light paragraphs at 24px, Book for small text, a short and very large Bold headline, and letter-spacing left at 0. See [docs/nothing-sans.md](nothing-sans.md) for the full setting, its known spacing issues, what was tried and rejected, and how to evaluate changes. The project photo sites use the same setting; see [docs/photo-sites.md](photo-sites.md).

## Fixed-width typeface

`JetBrainsMono NFM` (JetBrains Mono, Nerd Fonts Mono build) is the fixed-width typeface: terminals, code, and number-heavy tables such as ledgers and spreadsheet-style pages. It matches the terminal font, and the Nerd Fonts build adds the terminal's icon glyphs at single width. Its files are in `assets/typefaces/monospace/` (Regular, Bold, Italic, Bold Italic), unchanged from the Nerd Fonts 3.5.1 release of JetBrains Mono 2.304.

It is licensed under the SIL Open Font License 1.1 (`assets/typefaces/monospace/OFL.txt`), so it may be committed, bundled, and served anywhere. Keep `OFL.txt` with the files whenever they are copied into a project.

On the web, serve the files from the project with `@font-face` rather than relying on an installed copy: Safari does not expose user-installed fonts to web pages.

## Core pairings

| Pairing | Use | Personality |
| --- | --- | --- |
| `Tiempos Text` + `Söhne` | Core identity system | Modern, editorial, precise, operator-oriented |
| `AGaramondPro-Regular` + `Proxima` | Snow Peak reference system | Heritage outdoor lifestyle, warm catalog/order-table feel |
| `Tiempos Text` + `Proxima` | Gear notes, inventory ledgers, field-manual artifacts | Serious but warm |
| `Tiempos Text` + `Söhne` + `Proxima` | Tiered system | Tiempos for editorial identity, Söhne for core UI/operator work, Proxima for gear-ledger or Snow Peak-inspired artifacts |

## Snow Peak reference

Snow Peak's order page provides a useful reference for refined outdoor/lifestyle typography.

![Snow Peak order-page typography reference](../assets/typefaces/snow-peak-order-page-example.png)

Observed display serif:

| Property | Value |
| --- | --- |
| `font-family` | `AGaramondPro-Regular` with site fallback declared as `sans-serif` |
| `font-size` | `58px` |
| `font-weight` | `400` |
| `line-height` | `62px` |
| `letter-spacing` | `normal` |
| `text-transform` | `none` |

Observed table/body sans-serif:

| Property | Value |
| --- | --- |
| `font-family` | `Proxima, sans-serif` |
| `font-size` | `16px` |
| `font-weight` | `400` |
| `line-height` | `24px` |
| `color` | `rgb(32, 32, 32)` |

## Spreadsheet and inventory use

For Snow Peak-inspired inventory or gear-ledger spreadsheets, `Proxima` is an approved reference typeface.

The Snow Peak Inventory workbook tested this table style successfully:

| Setting | Value |
| --- | --- |
| Typeface | `Proxima` |
| Size | `12 pt` |
| Weight | regular |
| Color | black |
| Background | white |
| Borders | solid black table borders |
| Gridlines | hidden |
| Alignment | left-aligned text, vertically centered |
| Images | centered horizontally and vertically |

`Proxima` may appear as a blank font field in Google Sheets when set through automation, but the visual result can still be preferable to the native `Proxima Nova` option.

## Usage guidance

Use `Tiempos Text` when the work needs an editorial, literary, or reflective voice.

Use `Söhne` when the work needs precision, interface clarity, or operator-system restraint.

Use `Proxima` when the work needs warmth, catalog utility, gear-ledger readability, or Snow Peak-inspired outdoor product language.

Use `AGaramondPro-Regular` as a reference point for Snow Peak's display language. Do not assume it should replace `Tiempos Text` in the core system.

## Practical rule

The core system remains:

| Role | Typeface |
| --- | --- |
| Serif identity | `Tiempos Text` |
| Sans-serif identity | `Söhne` |
| Fixed-width | `JetBrainsMono NFM` |

The Snow Peak-inspired subsystem is:

| Role | Typeface |
| --- | --- |
| Heritage display reference | `AGaramondPro-Regular` |
| Product/table utility reference | `Proxima` |

For gear, outdoor, inventory, or field-manual artifacts, `Tiempos Text + Proxima` is a strong hybrid mode.

## Asset handling

Keep the brand font files under `assets/typefaces/`, but never commit them. The sans-serif (`assets/typefaces/sansserif/`) and serif (`assets/typefaces/serif/`) files are licensed to Nothing LLC and Howblue Ltd and may be used for the license holder's personal work as well, but this repository is public, so `.gitignore` excludes those folders. A local checkout holds the files in place, and other repositories copy them from there (the photo sites do this with `scripts/sync-fonts.sh`; see [docs/photo-sites.md](photo-sites.md#fonts)). A new machine gets them from the license holder's copy, not from git.

Commit open-licensed fonts (SIL Open Font License) with their license file, as with `assets/typefaces/monospace/`.

Do not commit font files that neither company holds a license for, such as `Tiempos Text`, `Söhne`, `AGaramondPro-Regular`, or `Proxima`. For those, document roles, usage, examples, and fallbacks only.

Private or unredacted screenshots belong under ignored private source-sample directories.

Only redacted, public-safe reference images should be committed under `assets/`.
