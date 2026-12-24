# App screens

> How the App components form complete screens, from the first start to settings.


A screen has a top bar, one scrolling area, and the bottom bars. The bars stay
in place.

```html
<body class="pja pja--screen">
  <header class="pja-bar">…</header>
  <main class="pja-view">…</main>
  <nav class="pja-tabs" aria-label="Main">…</nav>
</body>
```

`pja--screen` fills the display on a phone. From 640 px it shows the app as a
centred column of at most 402 px. To use the whole window instead, see
[Desktop screens](/docs/app/desktop/). The bars respect the safe areas of the device.

## Detail

{{< app-screens >}}
{{< app-screen "Detail screen" both >}}
<div class="pja-bar"><button class="pja-btn pja-btn--ghost" type="button">{{< app-icon "chevron-left" >}} Back</button><span style="flex:1"></span><button class="pja-icon-btn" type="button" aria-label="Bookmark" aria-pressed="true">{{< app-icon "bookmark" >}}</button><button class="pja-icon-btn" type="button" aria-label="Notify me" aria-pressed="false">{{< app-icon "bell" >}}</button></div>
<div class="pja-view">
  <div class="pja-card__meta"><span class="pja-badge pja-badge--urgent">Urgent</span><time>8:42</time></div>
  <div class="pja-head"><div class="pja-title">Approve release to production</div><p class="pja-sub">Platform team · Release</p></div>
  <p class="pja-lead">All checks passed. One approval is missing before the noon window.</p>
  <div class="pja-section"><div class="pja-heading">What changes</div></div>
  <p class="pja-text">Two services move to the new queue. Customers will not notice an interruption.</p>
  <div class="pja-section"><div class="pja-heading">Attachment</div></div>
  <button class="pja-row" type="button">{{< app-icon "paperclip" >}}<span class="pja-row__body"><span class="pja-row__title">Release notes.pdf</span><span class="pja-caption">Open document</span></span>{{< app-icon "chevron-right" >}}</button>
  <button class="pja-btn pja-btn--secondary pja-btn--block" type="button">Ask a question</button>
  <button class="pja-btn pja-btn--block" type="button">{{< app-icon "check" >}} Approve release</button>
</div>
{{< /app-screen >}}
{{< /app-screens >}}

A **detail** screen repeats the badge and the title of the card, then gives the
reason in one lead paragraph. The filled accent button comes last.

## Setup and settings

{{< app-screens >}}
{{< app-screen "Setup screen" >}}
<div class="pja-setup"><div class="pja-steps" role="img" aria-label="Step 2 of 4"><i></i><i class="pja-steps__on"></i><i></i><i></i></div>
<div class="pja-setup__body"><span class="pja-setup__icon">{{< app-icon "shield" >}}</span><div class="pja-display">Allow cloud AI?</div><p class="pja-text">Summaries are written by an outside provider. You can change this at any time.</p><div role="radiogroup" aria-label="Cloud AI"><button class="pja-choice" type="button" role="radio" aria-checked="true"><span class="pja-row__title">Allow</span><span class="pja-caption">You can see everything that was sent</span></button><button class="pja-choice" type="button" role="radio" aria-checked="false"><span class="pja-row__title">Not now</span><span class="pja-caption">Everything else still works</span></button></div></div>
<div class="pja-setup__nav"><button class="pja-btn pja-btn--ghost" type="button">Back</button><button class="pja-btn" type="button">Continue</button></div></div>
{{< /app-screen >}}
{{< app-screen "Settings screen" >}}
<div class="pja-bar"><button class="pja-switcher" type="button">{{< app-icon "arrows-exchange" >}} My projects</button></div>
<div class="pja-view"><div class="pja-head"><div class="pja-title">More</div></div>
<div class="pja-section"><div class="pja-heading">Library</div></div>
<button class="pja-row" type="button">{{< app-icon "bookmark" >}}<span class="pja-row__body"><span class="pja-row__title">Bookmarks</span><span class="pja-caption">3 saved</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "heart" >}}<span class="pja-row__body"><span class="pja-row__title">Favourites</span><span class="pja-caption">2 items</span></span>{{< app-icon "chevron-right" >}}</button>
<div class="pja-section"><div class="pja-heading">Team and AI</div></div>
<button class="pja-row" type="button">{{< app-icon "users" >}}<span class="pja-row__body"><span class="pja-row__title">Team</span><span class="pja-caption">4 connected</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button" role="switch" aria-checked="true"><span class="pja-row__body"><span class="pja-row__title">Daily summary</span><span class="pja-caption">Every morning at 7:00</span></span><span class="pja-switch"></span></button></div>
<div class="pja-tabs"><button class="pja-tab" type="button">{{< app-icon "home" >}} Today</button><button class="pja-tab" type="button">{{< app-icon "activity" >}} Runs</button><button class="pja-tab" type="button">{{< app-icon "bookmark" >}} Library</button><button class="pja-tab" type="button" aria-current="page">{{< app-icon "settings" >}} More</button></div>
{{< /app-screen >}}
{{< /app-screens >}}

**Setup** asks one question per screen, in the middle of the display. The steps
show how much is left. Continue stays disabled until the question is answered,
and every optional step can be skipped.

**Settings** group rows under short headings. A row shows its current value in
the second line, so people do not have to open it.

## Lists and forms

{{< app-screens >}}
{{< app-screen "List screen" >}}
<div class="pja-bar"><button class="pja-switcher" type="button">{{< app-icon "arrows-exchange" >}} My projects</button></div>
<div class="pja-banner">You are offline. Changes are sent later.</div>
<div class="pja-view"><div class="pja-head"><div class="pja-head__line"><div class="pja-title">Runs</div><div style="display:flex"><button class="pja-icon-btn" type="button" aria-label="Sort">{{< app-icon "list" >}}</button><button class="pja-icon-btn" type="button" aria-label="New run">{{< app-icon "plus" >}}</button></div></div><p class="pja-sub">5 this week · 1 new</p></div>
<div class="pja-chips"><button class="pja-chip" type="button" aria-pressed="true">All</button><button class="pja-chip" type="button" aria-pressed="false">Running</button><button class="pja-chip" type="button" aria-pressed="false">Failed</button></div>
<button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge">Audit</span><span class="pja-badge pja-badge--new">New</span><time>8:42</time></span><span class="pja-card__title">Policy audit finished</span><span class="pja-card__text">20 services checked, two findings.</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Backup</span><span class="pja-badge pja-badge--done">Done</span><time>6:10</time></span><span class="pja-card__title">Nightly backup</span><span class="pja-card__text">Finished in 14 minutes.</span></button></div>
<div class="pja-mini"><div class="pja-mini__body"><div class="pja-row__title">Uploading report</div><div class="pja-caption">Waiting for a connection</div><span class="pja-mini__progress" style="width:35%"></span></div><button class="pja-icon-btn" type="button" aria-label="Cancel upload">{{< app-icon "x" >}}</button></div>
<div class="pja-tabs"><button class="pja-tab" type="button">{{< app-icon "home" >}} Today</button><button class="pja-tab" type="button" aria-current="page">{{< app-icon "activity" >}} Runs</button><button class="pja-tab" type="button">{{< app-icon "bookmark" >}} Library</button><button class="pja-tab" type="button">{{< app-icon "settings" >}} More</button></div>
{{< /app-screen >}}
{{< app-screen "Form screen" >}}
<div class="pja-bar"><button class="pja-btn pja-btn--ghost" type="button">{{< app-icon "chevron-left" >}} Back</button></div>
<div class="pja-view"><div class="pja-head"><div class="pja-title">New request</div></div>
<label class="pja-label" for="app-s1">What do you need?</label><input class="pja-field" id="app-s1" type="text" value="Options for the new site">
<div class="pja-label" id="app-s2">Due</div><div class="pja-chips" role="group" aria-labelledby="app-s2"><button class="pja-chip" type="button" aria-pressed="false">Today</button><button class="pja-chip" type="button" aria-pressed="true">Tomorrow</button><button class="pja-chip" type="button" aria-pressed="false">Friday</button></div>
<label class="pja-label" for="app-s3">Note</label><textarea class="pja-field" id="app-s3" placeholder="Optional"></textarea>
<button class="pja-btn pja-btn--block" type="button">Send request</button></div>
{{< /app-screen >}}
{{< /app-screens >}}

**Lists** start with the title and the numbers that matter, then the filters,
then the cards. New items come first.

**Forms** use one column and end with the primary button. The tab bar is hidden
on forms and detail screens, and Back leads to the previous screen.

## Rules for every screen

- One title, and at most one lead card and one filled accent button.
- Text wraps. Only the mini bar shortens it, because it opens the full item.
- Show work that takes longer than one second, and keep the screen usable.
- Say what happens offline. Keep what the person has entered and send it later.
- Use real headings, one `h1` for the screen title and `h2` for sections. The
  specimens on this page are not marked up as headings, because they are
  pictures of screens inside a page.


---
Source: https://projectious-work.github.io/brand/v4.0.0/docs/app/screens/index.md
