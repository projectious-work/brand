# Use the App system in a product

> Files, setup for web and native apps, versions, and the review list of the App design system.


## Files

| File | Contents |
|---|---|
| [`tokens.css`](/downloads/app/tokens.css) | All values as CSS custom properties, prefix `--pja-` |
| [`components.css`](/downloads/app/components.css) | All components, prefix `pja-`. Needs `tokens.css` |
| [`tokens.json`](/downloads/app/tokens.json) | The same values for native apps, generators, and design tools |

The files are MIT-licensed. They work without a build step and without
JavaScript. The names do not overlap with the core files, so both can be
installed together.

## Web and web views

1. Copy both CSS files into your project, from the release you want to use.
2. Load the two typefaces from your own server. The brand supplies them as
   [Plus Jakarta Sans](/fonts/brand/plus-jakarta-sans-latin-variable.woff2) and
   [Source Sans 3](/fonts/brand/source-sans-3-latin-variable.woff2), both under
   the SIL Open Font License. Ship the licence texts with them.
3. Put `pja pja--screen` on the outermost element of the app.

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#f0f3f8" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#0c1420" media="(prefers-color-scheme: dark)">
  <link rel="stylesheet" href="fonts.css">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="components.css">
</head>
<body class="pja-page">
  <div class="pja pja--screen">…</div>
</body>
</html>
```

`viewport-fit=cover` lets the bars reach the edges of the display. Do not switch
off zoom in the viewport tag. `pja-page` colours the area around the app on a
wide window.

### Light and dark

Without further markup, the app follows the device. To offer a switch, set
`data-theme` on the `html` element, the same attribute that the core system uses:

| Setting in the app | Markup |
|---|---|
| Follow the device | No attribute |
| Light | `<html data-theme="light">` |
| Dark | `<html data-theme="dark">` |

Offer all three, with "Follow the device" as the default. Set the attribute
before the first paint, and update `theme-color` together with it. If your
product shows logos or pictures, supply a version for each appearance.

The colour tokens use the CSS function `light-dark()`. It needs Chrome 123,
Safari 17.5, or Firefox 120, all from 2024 or earlier. If you support older web
views, generate two sets of values from `tokens.json`.

## Native apps

Generate your constants from `tokens.json` during the build. Do not copy single
values by hand. Each colour entry looks like this:

```json
"surface": {
  "light": { "value": "#ffffff", "brand": "surfaces.surface.light" },
  "dark": { "value": "#142438", "brand": "scales.midnight.light.12" },
  "comment": "Cards, rows, chips, choices"
}
```

- `brand` names the core value that the colour must equal. It is missing on
  colours that belong to the App system alone.
- Type sizes are numbers in `pt` or `sp`. Connect them to the dynamic text
  setting of the platform.
- Pixel values are `pt` on iOS and `dp` on Android.
- Create one colour set with a light and a dark variant (asset catalog on iOS,
  `values-night` on Android), so system dialogs and keyboards match.

## Own components

Build a missing component from the tokens. Take the ground, surface, and raised
layers for depth and do not add a border or a colour. If the component would be
useful to others, propose it in the
[brand repository](https://github.com/projectious-work/brand/issues).

## AI agents

The [brand MCP server](/docs/ai/) knows the App tokens by their CSS names, such
as `--pja-color-surface`, and offers these pages and files as resources. They
start with `app-`.

## Change the system

Values live in `src/data/app.yaml`, and component styles in
`src/static/downloads/app/components.css`. After a change, run:

```console
uv run --script scripts/build_app_tokens.py
uv run --script scripts/build_brand_manifest.py
./scripts/verify.sh
```

The script stops if a shared colour differs from the core system, a contrast
pair is too low, or a component uses a value that is not a token.

## Where the design comes from

The design was developed as the prototype of a mobile app by projectious.work.
These points changed when it became a standard:

| Point | Prototype | Standard | Reason |
|---|---|---|---|
| Button fill | `#c44528` | `#cc4528` | Same value as the core system |
| Success, error text | `#6cc593`, `#f08a82` | `#6cc090`, `#f08b80` | Same values as the core system |
| Field edge | `#4d6883` | `#546a82` | Core value, reaches 3:1 on the field |
| Focus ring | Accent text | `#c5daf0` | The accent already means "current" |
| Buttons and fields | 46 px | 48 px | Touch target on Android |
| Chips, text links | 40 and 32 px | 44 px | Smallest touch area of the brand |
| Current tab | Colour only | Colour, bar, and weight | Visible without colour |
| Small text | 12.5 and 13.5 px | 13 px | One size instead of two |
| Appearance | Dark | Light and dark | The light values are new and come mostly from the core system |

## Review list

- [ ] The screen has one title and at most one filled accent button.
- [ ] Every status can be read without colour.
- [ ] Every control is at least 44 px high and has a name for screen readers.
- [ ] The screen has been checked in light and in dark.
- [ ] The focus ring is visible with a keyboard.
- [ ] Nothing is cut off at 200 percent text size and at 320 px width, except
      the mini bar.
- [ ] The screen works with reduced motion and with high contrast.
- [ ] Empty, loading, offline, and error states exist.


---
Source: https://projectious-work.github.io/brand/v4.1.0/docs/app/implementation/index.md
