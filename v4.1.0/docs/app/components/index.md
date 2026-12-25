# App components

> Every component of the App design system as a live specimen, with markup and rules.


The specimens use the published files
[`tokens.css`](/downloads/app/tokens.css) and
[`components.css`](/downloads/app/components.css). What you see here is what
your product gets. All class names start with `pja-` and work inside an element
with the class `pja`.

## Buttons

{{< app-demo label="Primary, secondary, ghost, danger, disabled" variant="inline" >}}
<button class="pja-btn" type="button">Send request</button>
<button class="pja-btn pja-btn--secondary" type="button">Save draft</button>
<button class="pja-btn pja-btn--ghost" type="button">Not now</button>
<button class="pja-btn pja-btn--danger" type="button">Disconnect</button>
<button class="pja-btn" type="button" disabled>Continue</button>
{{< /app-demo >}}

```html
<button class="pja-btn">Send request</button>
<button class="pja-btn pja-btn--secondary pja-btn--block">Save draft</button>
```

| Variant | Use |
|---|---|
| Primary | The one main action of a screen |
| `--secondary` | All other actions, alone or as a pair in `pja-pair` |
| `--ghost` | Back, skip, dismiss |
| `--danger` | An action that removes something |
| `--block` | Full width, at the end of a form or an article |

### Icon buttons and links

{{< app-demo label="Toggle off, toggle on, main media control, link" variant="inline" >}}
<button class="pja-icon-btn" type="button" aria-label="Bookmark" aria-pressed="false">{{< app-icon "bookmark" >}}</button>
<button class="pja-icon-btn" type="button" aria-label="Bookmark" aria-pressed="true">{{< app-icon "bookmark" >}}</button>
<button class="pja-round-btn" type="button" aria-label="Play">{{< app-icon "player-play" >}}</button>
<a class="pja-link" href="#badges">See source</a>
{{< /app-demo >}}

Every icon button needs an `aria-label`. A toggle carries `aria-pressed`, and
its label stays the same in both states.

## Badges

{{< app-demo label="Type, new, urgent, progress, done, AI" variant="inline" >}}
<span class="pja-badge">Report</span>
<span class="pja-badge pja-badge--new">New</span>
<span class="pja-badge pja-badge--urgent">Urgent</span>
<span class="pja-badge pja-badge--progress">In progress</span>
<span class="pja-badge pja-badge--done">Done</span>
<span class="pja-badge pja-badge--ai">{{< app-icon "sparkles" >}} AI</span>
{{< /app-demo >}}

Show at most three badges on a card, with the most urgent one first. Mark all
content that AI has written with the AI badge.

## Cards

{{< app-demo label="Unread, read, and the lead card" >}}
<button class="pja-card pja-card--unread" type="button"><span class="pja-card__meta"><span class="pja-badge">Report</span><span class="pja-badge pja-badge--new">New</span><time>8:42</time></span><span class="pja-card__title">Cloud costs for November</span><span class="pja-card__text">Down 6 percent. Storage is the largest item.</span><span class="pja-card__foot">Finance {{< app-icon "paperclip" >}}</span></button>
<button class="pja-card" type="button"><span class="pja-card__meta"><span class="pja-badge">Report</span><span class="pja-badge pja-badge--done">Read</span><time>Yesterday</time></span><span class="pja-card__title">Access review, fourth quarter</span><span class="pja-card__text">Three accounts were closed.</span></button>
<div class="pja-hero" style="margin-top:12px"><span class="pja-badge pja-badge--ai">{{< app-icon "sparkles" >}} AI summary</span><p class="pja-lead">Costs are down, and one access review is open.</p><a class="pja-link" href="#cards">See source</a></div>
{{< /app-demo >}}

```html
<button class="pja-card pja-card--unread">
  <span class="pja-card__meta">
    <span class="pja-badge pja-badge--new">New</span>
    <time datetime="2026-01-12T08:42">8:42</time>
  </span>
  <span class="pja-card__title">Cloud costs for November</span>
  <span class="pja-card__text">Down 6 percent.</span>
</button>
```

The whole card is one button or link, so it contains no other controls. The
lead card, `pja-hero`, appears once at the top of a screen and may contain them.

## Rows

{{< app-demo label="Navigation row, switch on, switch off" >}}
<button class="pja-row" type="button">{{< app-icon "users" >}}<span class="pja-row__body"><span class="pja-row__title">Team</span><span class="pja-caption">4 connected</span></span>{{< app-icon "chevron-right" >}}</button>
<button class="pja-row" type="button" role="switch" aria-checked="true"><span class="pja-row__body"><span class="pja-row__title">Daily summary</span><span class="pja-caption">Every morning at 7:00</span></span><span class="pja-switch"></span></button>
<button class="pja-row" type="button" role="switch" aria-checked="false"><span class="pja-row__body"><span class="pja-row__title">Cloud AI</span><span class="pja-caption">Texts stay on this device</span></span><span class="pja-switch"></span></button>
{{< /app-demo >}}

```html
<button class="pja-row" role="switch" aria-checked="true">
  <span class="pja-row__body">
    <span class="pja-row__title">Daily summary</span>
    <span class="pja-caption">Every morning at 7:00</span>
  </span>
  <span class="pja-switch"></span>
</button>
```

The whole row is the touch area. A switch takes effect at once. If the person
has to confirm first, use a choice and a button.

## Choices

{{< app-demo label="One of several options" >}}
<div role="radiogroup" aria-label="Role">
<button class="pja-choice" type="button" role="radio" aria-checked="true"><span class="pja-row__title">I review work</span><span class="pja-caption">Requests come to you</span></button>
<button class="pja-choice" type="button" role="radio" aria-checked="false"><span class="pja-row__title">I prepare work</span><span class="pja-caption">You send results to others</span></button>
</div>
{{< /app-demo >}}

Use choices for two to five options that need an explanation. Set
`role="radio"` and `aria-checked` inside a `radiogroup`, and support the arrow
keys.

## Chips

{{< app-demo label="Filter" >}}
<div class="pja-chips"><button class="pja-chip" type="button" aria-pressed="true">All</button><button class="pja-chip" type="button" aria-pressed="false">Reports</button><button class="pja-chip" type="button" aria-pressed="false">Runs</button><button class="pja-chip" type="button" aria-pressed="false">Requests</button></div>
{{< /app-demo >}}

Chips filter the list below them. They wrap onto a second line and do not
scroll sideways, so no filter is hidden.

## Fields

{{< app-demo label="Text, error, long text, slider" >}}
<label class="pja-label" for="app-f1" style="margin-top:0">What do you need?</label>
<input class="pja-field" id="app-f1" type="text" placeholder="For example: options for the new site">
<label class="pja-label" for="app-f2">Address</label>
<input class="pja-field" id="app-f2" type="text" value="example" aria-invalid="true" aria-describedby="app-f2e">
<span class="pja-error" id="app-f2e">Enter a complete address, such as example.com.</span>
<label class="pja-label" for="app-f3">Note</label>
<textarea class="pja-field" id="app-f3" placeholder="Optional"></textarea>
<label class="pja-label" for="app-f4">Length</label>
<input class="pja-range" id="app-f4" type="range" value="60">
{{< /app-demo >}}

The label stays above the field at all times. A placeholder only gives an
example. The text size of 16 px also keeps iOS from zooming into the page.

## Messages

{{< app-demo label="Banner, note, empty state, toast" >}}
<div class="pja-banner" style="margin-bottom:16px">You are offline. Changes are sent later.</div>
<div class="pja-note" style="margin:0 0 16px">The provider can read the text while it is processed.</div>
<div class="pja-empty" style="margin-bottom:16px"><div class="pja-heading">Nothing saved yet</div><p class="pja-caption">Tap the bookmark on a report to keep it here.</p><button class="pja-btn pja-btn--secondary" type="button">Go to reports</button></div>
<div class="pja-toast">Request sent</div>
{{< /app-demo >}}

| Part | Use |
|---|---|
| Banner | A state of the whole app that lasts, directly below the top bar |
| Note | Background information inside a screen |
| Empty state | Says what belongs here and offers the first step |
| Toast | Confirms an action for a few seconds. Give it `role="status"` |

Never put an error or an action into a toast, because it disappears. In the
markup, the toast stands directly before the bottom bars, so it covers neither
them nor the content.

## Switcher and menu

{{< app-demo label="Switches between accounts, teams, or roles" >}}
<button class="pja-switcher" type="button" aria-expanded="true" style="margin-bottom:8px">{{< app-icon "arrows-exchange" >}} My projects</button>
<div class="pja-menu" role="menu" aria-label="Workspace"><button class="pja-menu__item" type="button" role="menuitemradio" aria-checked="true"><span class="pja-row__title">My projects</span><span class="pja-caption">2 new</span></button><button class="pja-menu__item" type="button" role="menuitemradio" aria-checked="false"><span class="pja-row__title">Platform team</span><span class="pja-caption">No open requests</span></button></div>
{{< /app-demo >}}

## Bottom bars

{{< app-demo label="Mini bar and tab bar" >}}
<div class="pja-mini"><div class="pja-mini__body"><div class="pja-row__title">Release review, part 2</div><div class="pja-caption">12 of 34 min</div><span class="pja-mini__progress" style="width:35%"></span></div><button class="pja-icon-btn" type="button" aria-label="Pause">{{< app-icon "player-pause" >}}</button></div>
<div class="pja-tabs"><button class="pja-tab" type="button" aria-current="page">{{< app-icon "home" >}} Today</button><button class="pja-tab" type="button">{{< app-icon "activity" >}} Runs</button><button class="pja-tab" type="button">{{< app-icon "bookmark" >}} Library</button><button class="pja-tab" type="button">{{< app-icon "settings" >}} More</button></div>
{{< /app-demo >}}

```html
<nav class="pja-tabs" aria-label="Main">
  <a class="pja-tab" href="/today" aria-current="page"><svg>…</svg> Today</a>
  <a class="pja-tab" href="/runs"><svg>…</svg> Runs</a>
</nav>
```

Use three to five tabs, always with a label. The current tab has a bar, a bolder
label, and the accent colour. Tab labels grow with the text setting only up to
18 px; everything else grows without a limit. The mini bar shows one activity that continues
while the person moves through the app, such as playback or an upload.

## Setup steps

{{< app-demo label="Step 2 of 4" >}}
<div class="pja-steps" role="img" aria-label="Step 2 of 4"><i></i><i class="pja-steps__on"></i><i></i><i></i></div>
{{< /app-demo >}}


---
Source: https://projectious-work.github.io/brand/v4.1.0/docs/app/components/index.md
