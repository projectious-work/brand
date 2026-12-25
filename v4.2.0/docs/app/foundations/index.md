# App foundations

> Colours, measured contrast, type, spacing, shape, and motion of the App design system.


The tables on this page are rendered from `src/data/app.yaml`, the same file
that produces the downloads. Every colour has a light and a dark value. Below
each value you see whether it comes from the core system or exists only here.

## Colour

### Ground and layers

{{< app-colors "Ground and layers" >}}

{{< app-demo label="Three layers without borders, light and dark" >}}
<div style="display:grid;gap:12px"><div class="pja" data-theme="light" style="padding:16px;border-radius:12px"><span class="pja-caption">Ground, light</span><div style="margin-top:8px;padding:16px;border-radius:12px;background:var(--pja-color-surface)"><span class="pja-caption">Surface</span><div style="margin-top:8px;padding:16px;border-radius:10px;background:var(--pja-color-raised)"><span class="pja-caption">Raised</span></div></div></div><div class="pja" data-theme="dark" style="padding:16px;border-radius:12px"><span class="pja-caption">Ground, dark</span><div style="margin-top:8px;padding:16px;border-radius:12px;background:var(--pja-color-surface)"><span class="pja-caption">Surface</span><div style="margin-top:8px;padding:16px;border-radius:10px;background:var(--pja-color-raised)"><span class="pja-caption">Raised</span></div></div></div></div>
{{< /app-demo >}}

### Text

{{< app-colors "Text" >}}

### Accent

{{< app-colors "Accent" >}}

### Status

{{< app-colors "Status" >}}

{{< rules >}}
{{% do %}}
Keep one lead card on the raised layer per screen. Write the status as a word:
"Urgent", "Done", "Offline".
{{% /do %}}
{{% dont %}}
Add borders to cards, tint whole cards in a status colour, or place status
badges on the raised layer. Success text falls below 4.5:1 there.
{{% /dont %}}
{{< /rules >}}

## Contrast

Text needs at least 4.5:1, and the shapes and edges of controls need 3:1. The
token script calculates every pair below again on each run, for both
appearances, and fails if one is too low.

{{< app-contrast >}}

Surfaces differ from each other by less than 3:1 on purpose. A card is
recognised by its content and spacing, so its edge is not needed to use it. In
the high-contrast mode of the operating system, the components draw borders.

## Type

Sizes are in `rem` in the CSS file, so they follow the text size that the person
has set. Native apps map them to the scalable text styles of the platform.

{{< app-values "type" >}}

Read and unread differ in weight and colour strength, not in size. Use
`text-strong` at weight 800 for unread titles, and `text-secondary` at 600 for
read ones.

## Spacing

{{< app-values "spacing" >}}

## Corners

{{< app-values "radius" >}}

## Sizes

{{< app-values "size" >}}

48 px meets the touch targets of both iOS (44 pt) and Android (48 dp). Icon
buttons, chips, and links are 44 px high; on Android, keep 4 px free around them.

## Motion

{{< app-values "motion" >}}

Motion confirms an action and never delays it. With reduced motion switched on,
changes happen at once.

## Shadow

{{< app-values "shadow" >}}

## Icons

Use the [Tabler outline icons](/docs/interface/icons/) of the core system: 20 px
in rows and buttons, 24 px in the tab bar, 14 px in badges. There is one
addition: when a toggle such as a bookmark is on, the same outline glyph is
filled. The state is then visible without colour. Filled Tabler variants remain
excluded.


---
Source: https://projectious-work.github.io/brand/v4.2.0/docs/app/foundations/index.md
