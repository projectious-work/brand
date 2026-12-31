# Implementations

> Reference implementations for product shells, documentation, terminals, and portable brand surfaces.


Implementations translate the same semantic system into environments with
different constraints. They do not create a separate palette or visual
language for each tool.

{{< cards >}}
  {{< card title="Hugo" subtitle="The supported v0.3.2 documentation theme, extension contract, outputs, and upgrade checks." link="/docs/themes/hugo/" >}}
  {{< card title="Terminal" subtitle="Shell, multiplexer, editor, and terminal chrome in both dark and light treatments." link="/docs/themes/terminal/" >}}
  {{< card title="Standards pages" subtitle="Theme for the approval pages, git graph, and model charts of the company standards tool." link="/docs/themes/standards/" >}}
{{< /cards >}}

## Shared implementation rule

Start with semantic roles, preserve the three appearance contract where the
environment supports it, and document any platform limitation. A constrained
surface may expose fewer capabilities; it must not silently invent replacement
brand rules.

Web products use the
[`brand-theme-hugo-vanilla`](https://github.com/projectious-work/brand-theme-hugo-vanilla/)
reference implementation. Terminal and editor integrations use the dedicated
palette while keeping accent, status, syntax, and focus meanings consistent.


- [Hugo](https://projectious-work.github.io/brand/v4.4.0/docs/themes/hugo/index.md) — Apply the projectious.work brand through the supported Hugo theme, its public extension points, and site-owned content.
- [Terminal](https://projectious-work.github.io/brand/v4.4.0/docs/themes/terminal/index.md) — The default dark and optional light projectious.work terminal palettes, plus configuration for tmux, WezTerm, Kitty, Ghostty, iTerm2, and Zellij.
- [Standards pages](https://projectious-work.github.io/brand/v4.4.0/docs/themes/standards/index.md) — A ready-made theme for the HTML pages that the company standards tool generates.
