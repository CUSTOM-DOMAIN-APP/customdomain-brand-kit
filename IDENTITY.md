# CustomDomain™: identity specification

The written source of record behind **https://customdomain.ai/brand**.

The values below live as files in this repository: [tokens.css](./tokens.css), [tokens.json](./tokens.json) and the
drawings in [mark/](./mark). Every surface (console, widget, docs, website) copies from them. The
light colours were checked against the live brand page on 2026-09-26. The dark set, the radius scale, the tagline and
the one line description were added on 2026-12-04. The copy of this file served at customdomain.ai/brand still gives
the retired two-word name until the page is updated.

## 1. The mark

An oak. Two constructions:

**Flat** (lockups, favicon): six-circle canopy, rounded trunk 36×150 rx 18, two-stroke roots. Artboard 512×512.

**Grounded** (app icon, BIMI): same canopy language plus a horizon stroke at y=302 and a three-root flare.

Color: `#1c1917` on paper, `#fafaf9` on ink. Never green.

Files: `mark/cd-mark-ink.svg` and `mark/cd-mark-paper.svg` (flat), `mark/cd-mark-grounded-ink.svg` and
`mark/cd-mark-grounded-paper.svg` (grounded), `mark/cd-app-icon-ink.svg` and `mark/cd-app-icon-paper.svg` (grounded oak
on a rounded tile), `mark/cd-favicon.svg` (flat oak on a paper tile). The `ink` files are for light surfaces and the
`paper` files for dark ones.

## 2. The wordmark

The name is written **CustomDomain™**: one word, capital C and D, with a small raised ™. On customdomain.ai the
wordmark is the name set in Instrument Serif Regular, as the console header and the brand page show it.

The wordmark is the name set in Instrument Serif Regular. This kit ships no wordmark or lockup drawings. Older
serif wordmark and endorsement files set the retired two-word name and are not part of this kit.

Display type on the site is Instrument Serif Regular: the same face the wordmark uses on the site.

## 3. Color

Light set (the default):

| Token | Hex | Role |
|---|---|---|
| Ink | `#1c1917` | Body, logo on light, buttons |
| Ink soft | `#44403c` | Secondary body |
| Muted | `#6f6862` | Eyebrows, captions |
| Faint | `#a8a29e` | Placeholders |
| Paper | `#faf8f5` | Default page |
| Paper 2 | `#f4f1ec` | Alternating bands |
| Card | `#ffffff` | Raised surfaces |
| Line | `#e7e5e4` | Rules |
| Line soft | `#efece7` | Quiet rules inside a card |
| Live | `#15803d` | Status only |
| Live bg | `#f0f7f1` | Fill behind a live status |
| Accent | `#0f6b33` | Live hover |
| Warn | `#b91c1c` | Failure |
| Warn bg | `#fbf2f1` | Fill behind a failure |
| Button | `#1c1917` | Button fill |
| Button ink | `#faf8f5` | Text on a button |

Dark set (one set; a surface that has a dark theme uses these and no other dark values):

| Token | Hex | Role |
|---|---|---|
| Ink | `#fafaf9` | Body, logo on dark |
| Ink soft | `#d6d3d1` | Secondary body |
| Muted | `#a8a29e` | Eyebrows, captions |
| Faint | `#78716c` | Placeholders |
| Paper | `#0c0a09` | Default page |
| Paper 2 | `#141210` | Alternating bands |
| Card | `#1c1917` | Raised surfaces |
| Line | `#292524` | Rules |
| Line soft | `#211e1c` | Quiet rules inside a card |
| Live | `#4ade80` | Status only |
| Live bg | `#0f1f14` | Fill behind a live status |
| Accent | `#86efac` | Live hover |
| Warn | `#f87171` | Failure |
| Warn bg | `#2a1210` | Fill behind a failure |
| Button | `#fafaf9` | Button fill |
| Button ink | `#1c1917` | Text on a button |

Contrast on the dark Paper: Ink 18.9:1, Ink soft 13.3:1, Muted 7.8:1, Live 11.3:1, Warn 7.1:1, and Faint 4.1:1
(placeholders only). Live and Warn on their own fills are 6.3:1 or better. The dark Paper, Card, Line and Muted
values are the ones the console's dark theme already uses.

## 4. Type

Instrument Serif · Inter · Geist Mono.

## 5. Name

**CustomDomain™**: one word, capital C and capital D, with the ™, every time the product is meant. Never two
words ("Custom Domain"), never "Customdomain", never "CUSTOM DOMAIN" as a name in prose, and never without the ™.

The generic concept stays lowercase: "connect a custom domain", "custom domains for SaaS". The URL is
customdomain.ai, always lowercase. Never "Connect Domain" in prose. Code identifiers and package names
(`customdomain-js`, `@customdomain/react`) keep their own spelling.

CustomDomain™ is a product of EverJust Company.

## 6. Tagline and one line description

One of each. Every surface that shows either one pastes these exact strings (they are also the `tagline` and
`description` fields of [tokens.json](./tokens.json), which a script can read).

**Tagline:** Custom domains, without the friction.

**One line description:** Custom-domain onboarding for SaaS: automatic DNS, automatic SSL, and an edge that serves the traffic.

The tagline uses the generic term on purpose, so it carries no ™. The description is for page meta tags, package
metadata, the OpenAPI summary, READMEs and the organization profile. A headline on a page (the hero, a page title)
is copy, not the tagline, and may differ.

## 7. Radius

One scale, four steps. `--cd-radius` stays as the name of the large step (14px), which is what the brand page has
always published.

| Token | Value | Use |
|---|---|---|
| Small | 6px | Badges, chips, small toggles |
| Medium | 10px | Inputs, buttons, menu items |
| Large | 14px | Cards, dialogs, sheets, popovers |
| Full | 9999px | Avatars, status dots, pills |

Surfaces map their own radii onto these four; none keeps a fifth value.

## 8. The docs variant

The documentation site (docs.customdomain.ai) keeps its own look and is the one allowed variant of this
specification. It uses white `#ffffff` pages with ink `#0c0a09`, Geist and Geist Mono with no serif, a Geist 600
wordmark, 2px, 3px and 4px radii, and a black dark set. The name rule, the flat oak and the favicon (flat oak,
`#1c1917` on a `#faf8f5` tile) are not varied. See the README section "The docs variant" for the values side by side.
