# App design system

> The second projectious.work design system, made for mobile apps and other focused, touch-first products.


projectious.work has two design systems. The **core system** covers websites,
documentation, consoles, slides, and print. The **App system** described here
is an alternative for products that people hold in their hand and use in short
sessions. Both share the same identity. A product uses one of them.

{{< app-screens >}}
{{< app-screen "Start screen" both >}}
<div class="pja-bar"><button class="pja-switcher" type="button">{{< app-icon "arrows-exchange" >}} My projects</button></div>
<div class="pja-view">
  <div class="pja-head"><div class="pja-title">Good morning</div><p class="pja-sub">2 new · 1 in progress</p></div>
  <div class="pja-hero"><span class="pja-badge pja-badge--ai">{{< app-icon "sparkles" >}} AI summary</span><p class="pja-lead">One release needs your approval before noon. Everything else is on track.</p><a class="pja-link" href="#start-here">See source</a></div>
  <div class="pja-pair"><button class="pja-btn pja-btn--secondary" type="button">{{< app-icon "send" >}} Request</button><button class="pja-btn pja-btn--secondary" type="button">{{< app-icon "plus" >}} New run</button></div>
  <div class="pja-section"><div class="pja-heading">Runs</div><a class="pja-link" href="#start-here">All 3</a></div>
  <button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge pja-badge--urgent">Urgent</span><span class="pja-badge pja-badge--new">New</span><time>8:42</time></span><span class="pja-card__title">Approve release to production</span><span class="pja-card__text">All checks passed. One approval is missing.</span></button>
  <button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge pja-badge--progress">In progress</span><time>7:58</time></span><span class="pja-card__title">Nightly policy audit</span><span class="pja-card__text">14 of 20 services checked.</span></button>
</div>
<div class="pja-tabs"><button class="pja-tab" type="button" aria-current="page">{{< app-icon "home" >}} Today</button><button class="pja-tab" type="button">{{< app-icon "activity" >}} Runs</button><button class="pja-tab" type="button">{{< app-icon "bookmark" >}} Library</button><button class="pja-tab" type="button">{{< app-icon "settings" >}} More</button></div>
{{< /app-screen >}}
{{< /app-screens >}}

## Start here

{{< cards >}}
  {{< card title="App foundations" subtitle="Colours, contrast, type, spacing, shape, and motion." link="/docs/app/foundations/" >}}
  {{< card title="App components" subtitle="Every component as a live specimen with its markup." link="/docs/app/components/" >}}
  {{< card title="App screens" subtitle="How the parts form start, detail, list, and setup screens." link="/docs/app/screens/" >}}
  {{< card title="App desktop screens" subtitle="The same components in a large window, with sidebar and detail view." link="/docs/app/desktop/" >}}
  {{< card title="Use it in a product" subtitle="Files, setup for web and native apps, and the review list." link="/docs/app/implementation/" >}}
{{< /cards >}}

## Which system to use

| Your product | System |
|---|---|
| Mobile app, tablet app, or installable web app, also in a desktop window | **App** |
| Small companion window, such as a player or a status panel | **App** |
| Website, landing page, or documentation | Core |
| Console with tables, many columns, or long forms | Core |
| Slides, print, email, or social images | Core |

Decide once per product and stay with the decision. A website about an app uses
the core system and shows the app in screenshots.

## What makes it different

| | Core system | App system |
|---|---|---|
| Appearance | Light, navy dark, deep dark | Light and dark, both follow the device |
| Depth | Borders, with shadows on hover and overlays | Tonal layers without borders |
| Buttons and fields | 32, 40, or 48 px high | 48 px high |
| Corners | 3 to 13 px | 6 to 14 px |
| Titles | Weight 600 to 800, up to 48 px | Weight 800, 25 px |
| Main navigation | Header or sidebar | Tab bar at the bottom, sidebar on desktop |

## What both systems share

- The name, the logo, and all [trademark rules](/docs/governance/trademark/).
- Plus Jakarta Sans for headings and controls, Source Sans 3 for reading.
- Orange for the main action and the current place, never for decoration.
- One filled accent button on a screen.
- Tabler outline icons with a 1.5 px stroke.
- The [writing rules](/docs/) and the [accessibility rules](/docs/interface/accessibility/).

## Light and dark

Light and dark are equal. An app follows the setting of the device, and it may
offer its own switch. Layout, components, and sizes stay the same, only the
colour values change. The specimens in this section follow the appearance of
this site, so the switch at the top of the page changes them too. Screens
marked "light" or "dark" keep their appearance.


- [Foundations](https://projectious-work.github.io/brand/v4.1.0/docs/app/foundations/index.md) — Colours, measured contrast, type, spacing, shape, and motion of the App design system.
- [Components](https://projectious-work.github.io/brand/v4.1.0/docs/app/components/index.md) — Every component of the App design system as a live specimen, with markup and rules.
- [Screens](https://projectious-work.github.io/brand/v4.1.0/docs/app/screens/index.md) — How the App components form complete screens, from the first start to settings.
- [Desktop screens](https://projectious-work.github.io/brand/v4.1.0/docs/app/desktop/index.md) — The App design system on a large window, with sidebar, list and detail, and forms.
- [Implementation](https://projectious-work.github.io/brand/v4.1.0/docs/app/implementation/index.md) — Files, setup for web and native apps, versions, and the review list of the App design system.
