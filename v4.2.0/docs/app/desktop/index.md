# App desktop screens

> The App design system on a large window, with sidebar, list and detail, and forms.


An App product can also run in a browser or a desktop window. It keeps its
colours, components, and sizes. Only the arrangement changes: the tab bar turns
into a sidebar, and a list stays visible beside the open item.

The screens below are built from the same components as the phone screens. They
are laid out at 1440 × 900 px and shown at half size. The first two appear in
light and dark, the others follow the appearance of this site.

## Start

{{< app-desktop label="Start: summary and new items on the left, the day on the right" tab="today" both="true" >}}
<div class="pja-view">
<div class="pja-head"><div class="pja-head__line"><div class="pja-title">Good morning</div><div class="pja-actions"><button class="pja-btn pja-btn--secondary" type="button">{{< app-icon "send" >}} Request</button><button class="pja-btn pja-btn--secondary" type="button">{{< app-icon "plus" >}} New run</button></div></div><p class="pja-sub">2 new · 1 in progress</p></div>
<div class="pja-cols"><div>
<div class="pja-hero"><span class="pja-badge pja-badge--ai">{{< app-icon "sparkles" >}} AI summary</span><p class="pja-lead">One release needs your approval before noon. The nightly audit is still running, and November costs are down by 6 percent.</p><span class="pja-link">See source</span></div>
<div class="pja-section"><div class="pja-heading">Runs</div><span class="pja-link">All 5</span></div>
<button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge pja-badge--urgent">Urgent</span><span class="pja-badge pja-badge--new">New</span><time>8:42</time></span><span class="pja-card__title">Approve release to production</span><span class="pja-card__text">All checks passed. One approval is missing before the noon window.</span><span class="pja-card__foot">Platform team {{< app-icon "paperclip" >}}</span></button>
<button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge">Report</span><span class="pja-badge pja-badge--new">New</span><time>8:15</time></span><span class="pja-card__title">Cloud costs for November</span><span class="pja-card__text">Down 6 percent. Storage is the largest item.</span><span class="pja-card__foot">Finance</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Audit</span><span class="pja-badge pja-badge--progress">In progress</span><time>7:58</time></span><span class="pja-card__title">Nightly policy audit</span><span class="pja-card__text">14 of 20 services checked.</span></button>
</div><div>
<div class="pja-section" style="margin-top:0"><div class="pja-heading">Today</div></div>
<button class="pja-row" type="button">{{< app-icon "calendar" >}}<span class="pja-row__body"><span class="pja-row__title">Release window</span><span class="pja-caption">12:00 to 13:00</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "calendar" >}}<span class="pja-row__body"><span class="pja-row__title">Cost review</span><span class="pja-caption">15:30, with Finance</span></span>{{< app-icon "chevron-right" >}}</button>
<div class="pja-section"><div class="pja-heading">Requests</div><span class="pja-link">All 2</span></div>
<button class="pja-row" type="button">{{< app-icon "send" >}}<span class="pja-row__body"><span class="pja-row__title">Options for the new site</span><span class="pja-caption">Accepted · due Friday</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "send" >}}<span class="pja-row__body"><span class="pja-row__title">Supplier overview</span><span class="pja-caption">Waiting · due Monday</span></span>{{< app-icon "chevron-right" >}}</button>
<div class="pja-section"><div class="pja-heading">Saved</div></div>
<button class="pja-row" type="button">{{< app-icon "bookmark" >}}<span class="pja-row__body"><span class="pja-row__title">Release checklist</span><span class="pja-caption">Opened yesterday</span></span>{{< app-icon "chevron-right" >}}</button>
</div></div></div>
{{< /app-desktop >}}

The lead card and the new items take the wide column. The narrow column holds
short rows only.

## List and detail

{{< app-desktop label="Runs: the list stays open beside the selected item" tab="runs" mini="true" both="true" >}}
<div class="pja-view pja-list">
<div class="pja-head"><div class="pja-head__line"><div class="pja-title">Runs</div><button class="pja-icon-btn" type="button" aria-label="New run">{{< app-icon "plus" >}}</button></div><p class="pja-sub">5 today · 2 new</p></div>
<div class="pja-chips"><button class="pja-chip" type="button" aria-pressed="true">All</button><button class="pja-chip" type="button" aria-pressed="false">Running</button><button class="pja-chip" type="button" aria-pressed="false">Failed</button></div>
<button class="pja-card pja-card--unread" type="button" aria-current="true"><span class="pja-card__meta"><span class="pja-badge pja-badge--urgent">Urgent</span><time>8:42</time></span><span class="pja-card__title">Approve release to production</span><span class="pja-card__text">All checks passed. One approval is missing.</span></button>
<button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge">Report</span><span class="pja-badge pja-badge--new">New</span><time>8:15</time></span><span class="pja-card__title">Cloud costs for November</span><span class="pja-card__text">Down 6 percent. Storage is the largest item.</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Audit</span><span class="pja-badge pja-badge--progress">In progress</span><time>7:58</time></span><span class="pja-card__title">Nightly policy audit</span><span class="pja-card__text">14 of 20 services checked.</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Sync</span><span class="pja-badge pja-badge--done">Done</span><time>7:20</time></span><span class="pja-card__title">Customer data sync</span><span class="pja-card__text">All 4 regions are up to date.</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Backup</span><span class="pja-badge pja-badge--done">Done</span><time>6:10</time></span><span class="pja-card__title">Nightly backup</span><span class="pja-card__text">Finished in 14 minutes.</span></button>
</div>
<div class="pja-view pja-detail">
<div class="pja-head__line"><div class="pja-card__meta"><span class="pja-badge pja-badge--urgent">Urgent</span><span class="pja-caption">Today, 8:42</span></div><div style="display:flex"><button class="pja-icon-btn" type="button" aria-label="Bookmark" aria-pressed="true">{{< app-icon "bookmark" >}}</button><button class="pja-icon-btn" type="button" aria-label="Notify me" aria-pressed="false">{{< app-icon "bell" >}}</button></div></div>
<div class="pja-head"><div class="pja-title">Approve release to production</div><p class="pja-sub">Platform team · Release</p></div>
<p class="pja-lead">All checks passed. One approval is missing before the noon window.</p>
<div class="pja-section"><div class="pja-heading">What changes</div></div>
<p class="pja-text">Two services move to the new queue. Customers will not notice an interruption. If something fails, the previous version is back within five minutes.</p>
<div class="pja-section"><div class="pja-heading">Checks</div></div>
<div class="pja-row">{{< app-icon "check" >}}<span class="pja-row__body"><span class="pja-row__title">Tests</span><span class="pja-caption">412 passed</span></span><span class="pja-badge pja-badge--done">Done</span></div>
<div class="pja-row">{{< app-icon "shield" >}}<span class="pja-row__body"><span class="pja-row__title">Policy</span><span class="pja-caption">No findings</span></span><span class="pja-badge pja-badge--done">Done</span></div>
<div class="pja-row">{{< app-icon "users" >}}<span class="pja-row__body"><span class="pja-row__title">Approval</span><span class="pja-caption">1 of 2 people</span></span><span class="pja-badge pja-badge--progress">Waiting</span></div>
<div class="pja-section"><div class="pja-heading">Attachment</div></div>
<button class="pja-row" type="button">{{< app-icon "paperclip" >}}<span class="pja-row__body"><span class="pja-row__title">Release notes.pdf</span><span class="pja-caption">Open document</span></span>{{< app-icon "chevron-right" >}}</button>
<div class="pja-actions"><button class="pja-btn pja-btn--block" type="button">{{< app-icon "check" >}} Approve release</button><button class="pja-btn pja-btn--secondary pja-btn--block" type="button">Ask a question</button></div>
</div>
{{< /app-desktop >}}

On desktop, the selected card has the accent outline. Mark it with
`aria-current="true"`. An activity that continues in the
background, such as an upload, sits at the bottom of the sidebar.

## Form

{{< app-desktop label="New request: fields on the left, the choice of recipient on the right" tab="today" >}}
<div class="pja-view"><div class="pja-head"><div class="pja-title">New request</div><p class="pja-sub">Someone from your team gets it at once.</p></div>
<div class="pja-cols"><div class="pja-reading">
<label class="pja-label" for="app-d1" style="margin-top:0">What do you need?</label><input class="pja-field" id="app-d1" type="text" value="Options for the new site">
<div class="pja-label">Due</div><div class="pja-chips"><button class="pja-chip" type="button" aria-pressed="false">Today</button><button class="pja-chip" type="button" aria-pressed="true">Tomorrow</button><button class="pja-chip" type="button" aria-pressed="false">Friday</button><button class="pja-chip" type="button" aria-pressed="false">Next week</button></div>
<label class="pja-label" for="app-d2">Note</label><textarea class="pja-field" id="app-d2" style="min-height:168px">Compare three cities. Include rent, travel time, and the date we could move in.</textarea>
<div class="pja-label">Files</div>
<button class="pja-row" type="button">{{< app-icon "paperclip" >}}<span class="pja-row__body"><span class="pja-row__title">Requirements.pdf</span><span class="pja-caption">2 pages</span></span>{{< app-icon "x" >}}</button>
<div class="pja-actions"><button class="pja-btn pja-btn--block" type="button">Send request</button><button class="pja-btn pja-btn--ghost pja-btn--block" type="button">Save draft</button></div>
</div><div>
<div class="pja-label" style="margin-top:0">Who should do it?</div>
<button class="pja-choice" type="button" role="radio" aria-checked="true"><span class="pja-row__title">Platform team</span><span class="pja-caption">4 people, usually answers in one hour</span></button>
<button class="pja-choice" type="button" role="radio" aria-checked="false"><span class="pja-row__title">Finance</span><span class="pja-caption">2 people, usually answers in one day</span></button>
<button class="pja-choice" type="button" role="radio" aria-checked="false"><span class="pja-row__title">Research agent</span><span class="pja-caption">Writes a draft in a few minutes</span></button>
<div class="pja-note">You can withdraw a request until someone accepts it.</div>
</div></div></div>
{{< /app-desktop >}}

Text fields are at most 680 px wide. On a phone, the right column follows below
the left one.

## Settings

{{< app-desktop label="Settings: two columns of rows" tab="more" >}}
<div class="pja-view"><div class="pja-head"><div class="pja-title">More</div></div>
<div class="pja-cols pja-cols--even"><div>
<div class="pja-section"><div class="pja-heading">Library</div></div>
<button class="pja-row" type="button">{{< app-icon "bookmark" >}}<span class="pja-row__body"><span class="pja-row__title">Bookmarks</span><span class="pja-caption">3 saved</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "heart" >}}<span class="pja-row__body"><span class="pja-row__title">Favourites</span><span class="pja-caption">2 items</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "folder" >}}<span class="pja-row__body"><span class="pja-row__title">Files</span><span class="pja-caption">18 documents</span></span>{{< app-icon "chevron-right" >}}</button>
<div class="pja-section"><div class="pja-heading">Team</div></div>
<button class="pja-row" type="button">{{< app-icon "users" >}}<span class="pja-row__body"><span class="pja-row__title">Platform team</span><span class="pja-caption">4 connected</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button">{{< app-icon "users" >}}<span class="pja-row__body"><span class="pja-row__title">Finance</span><span class="pja-caption">2 connected</span></span>{{< app-icon "chevron-right" >}}</button>
</div><div>
<div class="pja-section"><div class="pja-heading">Notifications</div></div>
<button class="pja-row" type="button" role="switch" aria-checked="true"><span class="pja-row__body"><span class="pja-row__title">Daily summary</span><span class="pja-caption">Every morning at 7:00</span></span><span class="pja-switch"></span></button>
<button class="pja-row" type="button" role="switch" aria-checked="true"><span class="pja-row__body"><span class="pja-row__title">Urgent runs</span><span class="pja-caption">At once, also at night</span></span><span class="pja-switch"></span></button>
<button class="pja-row" type="button" role="switch" aria-checked="false"><span class="pja-row__body"><span class="pja-row__title">Finished runs</span><span class="pja-caption">Off</span></span><span class="pja-switch"></span></button>
<div class="pja-section"><div class="pja-heading">Privacy</div></div>
<button class="pja-row" type="button" role="switch" aria-checked="true"><span class="pja-row__body"><span class="pja-row__title">Cloud AI</span><span class="pja-caption">Sends texts to an outside provider</span></span><span class="pja-switch"></span></button>
<button class="pja-row" type="button">{{< app-icon "shield" >}}<span class="pja-row__body"><span class="pja-row__title">What was sent</span><span class="pja-caption">12 entries this week</span></span>{{< app-icon "chevron-right" >}}</button>
</div></div></div>
{{< /app-desktop >}}

## Setup

{{< app-desktop label="Setup: one question in the middle, without a sidebar" >}}
<div class="pja-setup"><div class="pja-steps" role="img" aria-label="Step 2 of 4"><i></i><i class="pja-steps__on"></i><i></i><i></i></div>
<div class="pja-setup__body"><span class="pja-setup__icon">{{< app-icon "shield" >}}</span><div class="pja-display">Allow cloud AI?</div><p class="pja-text">Summaries are written by an outside provider. You can change this at any time.</p><div><button class="pja-choice" type="button" role="radio" aria-checked="true"><span class="pja-row__title">Allow</span><span class="pja-caption">You can see everything that was sent</span></button><button class="pja-choice" type="button" role="radio" aria-checked="false"><span class="pja-row__title">Not now</span><span class="pja-caption">Everything else still works</span></button></div></div>
<div class="pja-setup__nav"><button class="pja-btn pja-btn--ghost" type="button">Back</button><button class="pja-btn" type="button">Continue</button></div></div>
{{< /app-desktop >}}

## Markup

One structure serves both sizes. Add `pja--adaptive` to the root and put the
parts into a `pja-shell`:

```html
<body class="pja pja--screen pja--adaptive">
  <div class="pja-shell">
    <div class="pja-side">
      <header class="pja-bar">…</header>
      <nav class="pja-tabs" aria-label="Main">…</nav>
    </div>
    <main class="pja-view pja-list">…</main>
    <section class="pja-view pja-detail" aria-label="Selected run">…</section>
  </div>
</body>
```

| Width of the app | Result |
|---|---|
| Below 1000 px | Phone layout: top bar, one view, tab bar |
| From 1000 px | Sidebar, then one view, or a list and a detail view |

The change follows the width of the app itself, so it also works in a small
window or a split view. In the phone layout, only the list is visible. Add
`pja-shell--detail` when an item is open, and the detail view replaces it.

| Class | Use |
|---|---|
| `pja-list`, `pja-detail` | List and open item, on the two views |
| `pja-cols` | A wide and a narrow column. `pja-cols--even` makes both equal |
| `pja-actions` | Buttons side by side on desktop |
| `pja-reading` | Limits text and forms to 680 px |

## Rules for large windows

- Keep the control sizes. A desktop screen has more room, not smaller parts.
- Use at most three columns: sidebar, list, and detail.
- Keep one lead card and one filled accent button per screen.
- Mouse users see a thin outline on hover. Nothing may appear only on hover.
- If a screen needs wide tables or dense data, use the
  [core system](/docs/interface/).


---
Source: https://projectious-work.github.io/brand/v4.2.0/docs/app/desktop/index.md
