---
title: Social and OG images
linkTitle: Social & OG
weight: 30
description: Templates for LinkedIn, GitHub, blog headers, and Open Graph cards.
---

## Priority

**LinkedIn and GitHub first**, blog second, Twitter/X as backup. The templates
are sized for those surfaces in that order.

## Template rules

- Backgrounds are **midnight or midnight-dark**, or white with an accent top
  bar.
- **`projectious.work` is always visible.**
- **Never place text over a busy background.**
- An accent glow circle at subtle opacity provides visual interest without
  competing with the text.
- Typography hierarchy is unchanged: Plus Jakarta Sans for headlines, Source
  Sans 3 for body.

{{< demo label="Open Graph card — 1200x630" variant="stack" >}}
<div class="pj-og">
  <span class="pj-vcard__glow"></span>
  <div class="pj-og__title">Bad software is a decision,<br>not a constraint.</div>
  <div class="pj-og__meta">projectious.work · Cloud · Agile · Agentic AI</div>
</div>
{{< /demo >}}

## Social preview of a repository

GitHub shows this image when somebody shares a link to the repository. Every
repository of projectious.work uses the same template, so that only the title and
the text change.

![Social preview image of the brand repository](/downloads/social-preview/brand.png)

1. Clone the newest release of
   [projectious-work/brand](https://github.com/projectious-work/brand/releases).
   The script needs `uv` and Chromium, which
   `uv run --with playwright playwright install chromium` installs.
2. In the clone, draw the image:

   ```sh
   uv run --script scripts/build_social_preview.py \
     --title "standards" \
     --text "Engineering rules for AI coding agents" \
     --output social-preview.png
   ```

3. On GitHub, open **Settings** of your repository, then **Social preview** >
   **Edit** > **Upload an image**. GitHub has no API for this step.

The title is the name of the repository or product, at most 60 characters. The text
says what it is; the script puts `projectious.work` in front of it. Both have room
for two lines. The script makes a long title smaller and stops if something still
does not fit.

The image is a PNG of 1280×640px, the size GitHub recommends, and stays below its
limit of 1 MB. Do not edit it afterwards, and do not build your own version: the
logo is part of the template. The template is for repositories of projectious.work
only. For everyone else the logo stays reserved, see
[Licensing](/docs/governance/licensing/).

## Open Graph

- 1200×630px.
- Headline at Display weight, capped at roughly 60 characters — longer headlines
  are truncated by most platforms anyway.
- The mark sits bottom-left or top-left, never centred.
- Test the rendering at 320px wide: most impressions are in a mobile timeline.

{{< rules >}}
{{% do %}}
Keep one message per card. Check contrast against the actual background, not the
design canvas.
{{% /do %}}
{{% dont %}}
Fill the card with a screenshot, use more than one accent element, or rely on
text smaller than 24px at 1200×630.
{{% /dont %}}
{{< /rules >}}
