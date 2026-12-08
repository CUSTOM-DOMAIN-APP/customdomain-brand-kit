<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/media/customdomain-mark-dark.png"><img src=".github/media/customdomain-mark.png" alt="CustomDomain™" width="56"></picture></p>
<h1 align="center">CustomDomain™ Brand Kit</h1>
<p align="center"><b>The name rule, tagline, mark, color tokens (light and dark), radius scale and type behind customdomain.ai, and the rules for using them.</b></p>
<p align="center"><a href="https://docs.customdomain.ai/docs"><img src="https://img.shields.io/badge/docs-docs.customdomain.ai-1c1917?style=flat" alt="docs"></a> <a href="#license"><img src="https://img.shields.io/badge/license-all%20rights%20reserved-1c1917?style=flat" alt="license"></a></p>
<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/media/widget-flow-dark.png"><img src=".github/media/widget-flow-light.png" alt="The CustomDomain™ widget: your user types their domain, signs in at their provider, and it goes live" width="860"></picture></p>

[Website](https://customdomain.ai) · [Docs](https://docs.customdomain.ai/docs) · [Console](https://app.customdomain.ai) · [Brand page](https://customdomain.ai/brand) · [IDENTITY.md](./IDENTITY.md)

**Status:** Specification, token files and mark files committed · public

|  |  |
|---|---|
| **What it is** | The canonical brand reference for CustomDomain™: name, tagline, mark, color, radius and type |
| **Who it's for** | Anyone putting the CustomDomain™ name or mark on a surface, inside the company or out |
| **Live at** | [customdomain.ai/brand](https://customdomain.ai/brand) · [github.com/CUSTOM-DOMAIN-APP](https://github.com/CUSTOM-DOMAIN-APP) |
| **Stack** | Markdown spec · CSS custom properties and JSON tokens · SVG marks · Instrument Serif, Inter, Geist Mono |
| **Status** | Light values checked against the live brand page on 2026-09-26; dark set, radius scale and tagline added 2026-12-04 |

CustomDomain™ is the product that lets a platform's users connect a domain they own. Its identity is a quiet,
warm one: near-black ink on paper, stone neutrals, an oak for a mark, one green kept for status, and three
typefaces. Everything on this page is what ships today on the brand page, the console and the hosted widget,
not an aspiration, which is the only way a brand reference stays worth opening. The documentation site is the one
recorded exception: see [The docs variant](#the-docs-variant).

## Why it exists

The identity has one written source of record, [IDENTITY.md](./IDENTITY.md), and one public page that renders
it, [customdomain.ai/brand](https://customdomain.ai/brand). Everything else (a slide deck, a GitHub badge, a
partner one-pager, an in-product empty state) ends up picking its own values unless something short and
current tells it what to use. An earlier version of this kit described a dark purple theme that no longer
ships anywhere; this version describes the stone palette that does.

One page that a person can read in ninety seconds settles that. Everything below is a value you can copy or a
rule short enough to remember, and every one of them was read off something that is live rather than out of a
deck.

A brand kit earns its keep in the moments nobody plans for: a partner asks for a logo an hour before their
launch post, a conference wants a mark for the sponsor wall, an engineer needs the right green for a status
pill at eleven at night. Each of those is a small decision that gets made either from this page or from a
screenshot. This page is cheaper and it is right.

## What it covers

- **The name.** *CustomDomain™*: one word, capital C and D, with the ™. The generic concept stays lowercase ("a custom domain"), and `customdomain.ai` stays lowercase because it is a hostname. Never "Connect Domain".
- **The tagline and one line description.** One of each, in section 6 of [IDENTITY.md](./IDENTITY.md) and in `tokens.json`, for every surface to paste.
- **The mark.** An oak, in two constructions: flat for lockups and favicons, grounded for app icons and BIMI. Drawings are in [mark/](./mark).
- **Color.** Ink on paper, stone neutrals for text and surfaces, and one green that means "live" and nothing else. One light set and one dark set.
- **Radius.** One scale of four steps (6, 10, 14 and full).
- **Type.** Instrument Serif for headlines, Inter for interface text, Geist Mono for facts and values.
- **The docs variant.** The one surface that keeps its own look, and what it keeps.
- **Usage rules.** What not to do with the name and the mark.
- **Asset inventory.** Which files are committed here and which still live in the design source.

## Quickstart

Copy [tokens.css](./tokens.css) (or read [tokens.json](./tokens.json)). They work as plain custom properties
anywhere. The light set is the default and the dark set applies under `.dark` or `[data-theme="dark"]`:

```css
:root {
  --cd-ink: #1c1917;
  --cd-ink-soft: #44403c;
  --cd-muted: #6f6862;
  --cd-faint: #a8a29e;
  --cd-paper: #faf8f5;
  --cd-paper-2: #f4f1ec;
  --cd-card: #ffffff;
  --cd-line: #e7e5e4;
  --cd-line-soft: #efece7;
  --cd-live: #15803d;
  --cd-live-bg: #f0f7f1;
  --cd-accent: #0f6b33;
  --cd-warn: #b91c1c;
  --cd-warn-bg: #fbf2f1;
  --cd-btn: #1c1917;
  --cd-btn-ink: #faf8f5;
  --cd-serif: "Instrument Serif", Georgia, "Times New Roman", serif;
  --cd-sans: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
  --cd-mono: "Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  --cd-wrap: 1120px;
  --cd-radius-sm: 6px;
  --cd-radius-md: 10px;
  --cd-radius-lg: 14px;
  --cd-radius-full: 9999px;
  --cd-radius: var(--cd-radius-lg);
  --cd-shadow: 0 1px 2px rgba(28,25,23,.04), 0 12px 40px -18px rgba(28,25,23,.22);
}
```

The block above is the light set only; [tokens.css](./tokens.css) is the file to copy, because it also holds the
dark set. The same values as JSON, and the mark itself, straight from this repository:

```bash
curl -O https://raw.githubusercontent.com/CUSTOM-DOMAIN-APP/customdomain-brand-kit/main/tokens.json
curl -O https://raw.githubusercontent.com/CUSTOM-DOMAIN-APP/customdomain-brand-kit/main/mark/cd-mark-ink.svg   # the flat oak, ink, 512×512
```

## Design tokens

**Color.** Ink `#1c1917` carries body text, the logo on light surfaces, and buttons. Ink soft `#44403c` is
secondary body text, Muted `#6f6862` is eyebrows and captions, and Faint `#a8a29e` is placeholders only. Pages
sit on Paper `#faf8f5`, alternating bands on Paper 2 `#f4f1ec`, raised surfaces on Card `#ffffff`, and rules
are Line `#e7e5e4`. Live `#15803d` is for status only, with Accent `#0f6b33` as its hover. Warn `#b91c1c` means
failure. The dark set and the full tables, with roles, are section 3 of [IDENTITY.md](./IDENTITY.md).

**Type.** Three faces, all loaded from Google Fonts on the live site:

| Use | Face | Stack |
|---|---|---|
| Headlines only | Instrument Serif Regular | `"Instrument Serif", Georgia, "Times New Roman", serif` |
| Interface and body | Inter | `"Inter", system-ui, -apple-system, "Segoe UI", sans-serif` |
| Facts, hex values, domains, records | Geist Mono | `"Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace` |
| Wordmark on the site | Instrument Serif Regular, the name written CustomDomain™ | |

**The mark.** An oak. The flat construction (lockups, favicon) is a six-circle canopy, a rounded trunk 36×150
with rx 18, and two-stroke roots on a 512×512 artboard. The grounded construction (app icon, BIMI) keeps the
canopy language and adds a horizon stroke at y=302 and a three-root flare. The mark is `#1c1917` on paper and
`#fafaf9` on ink.

**Geometry.** Content width 1120px, a radius scale of 6, 10, 14 and full (14px is `--cd-radius`, the large step), and one soft shadow for raised surfaces (`--cd-shadow` above).

## Asset inventory and layout

| Asset | Where it lives | State |
|---|---|---|
| Oak mark, flat and grounded, ink and paper (SVG) | [mark/](./mark): `cd-mark-*.svg`, `cd-mark-grounded-*.svg` | Committed |
| App icon (ink and paper) and favicon (SVG) | [mark/](./mark): `cd-app-icon-*.svg`, `cd-favicon.svg` | Committed |
| Wordmark and lockup drawings | Not in this kit | Not included |
| Tokens | [tokens.css](./tokens.css) and [tokens.json](./tokens.json) | Committed; `scripts/check-kit.py` fails when they differ |
| Written spec | [IDENTITY.md](./IDENTITY.md) | Current; the copy on the brand page still has the old name rule |
| PNG sizes, BIMI file, social covers, avatars, product shots | Design source; some public on [customdomain.ai/brand](https://customdomain.ai/brand) | Not committed here |
| Provider wall, demo capture, console screenshots | [`.github` repo, `assets/`](https://github.com/CUSTOM-DOMAIN-APP/.github/tree/main/assets) (public) | `connect-flow-demo.gif` is 3.5 MB: copy it, never hotlink it |

The files in `mark/` name their colour in the file name: `ink` files are drawn in `#1c1917` for light surfaces and
`paper` files in `#fafaf9` for dark ones. Run `python3 scripts/check-kit.py` before changing any of them: it checks
that the token files agree, that every drawing is well formed, that no drawing sets the retired two-word name, and
that IDENTITY.md carries the tagline and description from `tokens.json`.

The design source also holds a green variant of the mark (`cd-mark-live.svg`, `#15803d`). It is not in this
repository and it contradicts the "never green" rule, so do not use it as the logo.

## The docs variant

The documentation site, docs.customdomain.ai, keeps its own look. It is the one allowed variant of this kit.

| | Kit | Docs variant |
|---|---|---|
| Page background | Paper `#faf8f5` | White `#ffffff` |
| Ink | `#1c1917` | `#0c0a09` |
| Faces | Instrument Serif, Inter, Geist Mono | Geist and Geist Mono, no serif |
| Wordmark | Instrument Serif Regular | Geist 600, with the oak at 28px and a "Docs" label |
| Radius | 6px, 10px, 14px and full | 2px, 3px and 4px |
| Dark set | Page `#0c0a09`, bands `#141210`, cards `#1c1917` | Page `#000000`, bands and raised surfaces `#0c0a09` |

What stays the kit's, with no variation: the name rule (**CustomDomain™** in visible text), the oak mark drawn flat
in the text color and never redrawn, and the favicon, which is the flat oak in `#1c1917` on a `#faf8f5` tile.
Page titles, descriptions and share tags in the docs carry the name without the ™.

## Usage rules

- Write the name as **CustomDomain™** every time the product is meant: one word, capital C and D, with the ™. Never "Custom Domain", "Customdomain" or "CUSTOM DOMAIN" as the name.
- Do not use older wordmark, lockup or endorsement files from the design source or the brand page; they set the retired two-word name.
- The oak is ink on paper or `#fafaf9` on ink. Never green, never a second color, never an outline.
- Do not recolor, rotate, outline or add effects to the mark, and do not redraw it.
- Green `#15803d` means live status and nothing else. It is not a brand accent for decoration.
- Instrument Serif is for headlines and the wordmark. It is not body text.
- The brand page files may be used for accurate reference to CustomDomain™. Do not redraw them, and do not imply a partnership that has not been announced.
- Shields.io badges across this organization use ink `1c1917` in the flat style, which is also the brand ink.
- Product names in this family are written on their own terms: **CustomDomain™**, **Custom Agents**, **CustomPortal**, **JustMail**.

## Limitations

- **No wordmark or lockup drawings.** None are included; the name is written CustomDomain™ in running text.
- **No PNG sizes and no BIMI file here.** Those live in the design source and on the brand page.
- **No build script for the downloads.** The only script here, `scripts/check-kit.py`, checks the kit; the script that renders PNG sizes lives with the design source.
- **The brand page lags this repository.** customdomain.ai/brand and the IDENTITY.md it serves still state the two-word name rule and have no tagline, dark set or radius scale. Until the page is updated, this repository is the current source.

## Related

- [.github](https://github.com/CUSTOM-DOMAIN-APP/.github): the organization profile and the public product imagery in `assets/`
- [docs](https://github.com/CUSTOM-DOMAIN-APP/docs): the CustomDomain™ documentation source, rendered at [docs.customdomain.ai](https://docs.customdomain.ai/docs)
- [customdomain-sdk](https://github.com/CUSTOM-DOMAIN-APP/customdomain-sdk): the browser SDK and the embeddable widget it opens

## Support

- **Docs:** [docs.customdomain.ai](https://docs.customdomain.ai/docs)
- **Questions and ideas:** [GitHub Discussions](https://github.com/CUSTOM-DOMAIN-APP/docs/discussions)
- **Bugs and corrections:** [open an issue](https://github.com/CUSTOM-DOMAIN-APP/customdomain-brand-kit/issues) on this repository
- **Service status:** [status.customdomain.ai](https://status.customdomain.ai)
- **Account and billing:** connect@customdomain.ai
- **Security:** report privately to security@customdomain.ai, never in a public issue. Policy: [app.customdomain.ai/security](https://app.customdomain.ai/security)

## License

No open source license applies to the assets or to this specification: all rights reserved. The CustomDomain™
name, the oak mark and the wordmark are trademarks of EverJust Company. The color values, type scale and usage
rules on this page are published so that partners and press can represent the product correctly, and may be
quoted for that purpose. For anything else, ask first. CustomDomain™ is a product of EverJust Company.
