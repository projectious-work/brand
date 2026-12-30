#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6,<7"]
# ///
"""Generate the bounded public brand manifest consumed by the MCP server."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import yaml
from build_app_tokens import rows as app_rows

ROOT = Path(__file__).resolve().parents[1]
config = (ROOT / "src/hugo.yaml").read_text()
match = re.search(r'^  version: "([^"]+)"$', config, re.MULTILINE)
if not match:
    raise RuntimeError("src/hugo.yaml has no params.version")
version = match.group(1)
brand = yaml.safe_load((ROOT / "src/data/brand.yaml").read_text())

resource_rows = (
    ("identity", "normative", "src/content/docs/_index.md"),
    ("terminology", "normative", "src/content/docs/terminology.md"),
    ("ai-guide", "normative", "src/content/docs/ai/index.md"),
    ("foundations", "normative", "src/content/docs/foundations/_index.md"),
    ("tokens-guide", "normative", "src/content/docs/tokens.md"),
    ("logo", "normative", "src/content/docs/logo/_index.md"),
    ("typography", "normative", "src/content/docs/foundations/typography.md"),
    ("components", "normative", "src/content/docs/interface/components.md"),
    ("rendered-specimens", "example", "src/content/docs/interface/code.md"),
    ("app-guide", "normative", "src/content/docs/app/_index.md"),
    ("app-foundations", "normative", "src/content/docs/app/foundations.md"),
    ("app-components", "normative", "src/content/docs/app/components.md"),
    ("app-screens", "normative", "src/content/docs/app/screens.md"),
    ("app-desktop", "normative", "src/content/docs/app/desktop.md"),
    ("app-implementation", "normative", "src/content/docs/app/implementation.md"),
    ("collateral", "normative", "src/content/docs/collateral/_index.md"),
    ("licensing", "normative", "src/content/docs/governance/licensing.md"),
    ("trademark", "normative", "src/content/docs/governance/trademark.md"),
    ("provenance", "normative", "src/content/docs/governance/provenance.md"),
    ("changelog", "normative", "CHANGELOG.md"),
    ("migrations", "normative", "CHANGELOG.md"),
    ("tokens-json", "download", "src/static/downloads/tokens/tokens.json"),
    ("tokens-css", "download", "src/static/downloads/tokens/variables.css"),
    ("tokens-tailwind", "download", "src/static/downloads/tokens/tailwind.config.js"),
    ("app-tokens-json", "download", "src/static/downloads/app/tokens.json"),
    ("app-tokens-css", "download", "src/static/downloads/app/tokens.css"),
    ("app-components-css", "download", "src/static/downloads/app/components.css"),
    ("standards-theme-guide", "normative", "src/content/docs/themes/standards.md"),
    ("standards-theme", "download", "src/static/downloads/standards-theme/theme.toml"),
)
resources = [
    {"id": identifier, "kind": kind, "path": path}
    for identifier, kind, path in resource_rows
]

tokens = {
    item["token"]: {"value": item["hex"], "role": item["use"]} for item in brand["core"]
}


def token_slug(value: str) -> str:
    """Turn a name such as `LogoInk` into `logo-ink`."""
    value = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", value)
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


for name, scale in brand["scales"].items():
    appearances = {
        "light": scale["light"],
        "deep": scale["dark"],
        "navy": scale.get("navy", scale["dark"]),
    }
    for appearance, values in appearances.items():
        for index, value in enumerate(values, 1):
            tokens[f"--{name}-{appearance}-{index}"] = {
                "value": value,
                "role": brand["stepRoles"][index - 1],
                "appearance": appearance,
            }

for item in brand["semantic"]:
    role = item["role"].lower()
    for appearance in ("light", "navy", "deep"):
        dark = appearance != "light"
        values = {
            "": item["darkSolid"] if dark else item["lightSolid"],
            "-bg": item["darkTint"] if dark else item["lightTint"],
            "-fg": item["darkOnTint"] if dark else item["lightOnTint"],
        }
        for suffix, value in values.items():
            tokens[f"--color-{role}-{appearance}{suffix}"] = {
                "value": value,
                "role": item["use"],
                "appearance": appearance,
            }
    for mode in ("light", "dark"):
        tokens[f"--on-solid-{role}-{mode}"] = {
            "value": item[f"{mode}OnSolid"],
            "role": f"Text on a fill in the solid {role} colour",
            "appearance": "light" if mode == "light" else "navy and deep",
        }

for item in brand["surfaces"]:
    for appearance in ("light", "navy", "deep"):
        tokens[f"{item['token']}-{appearance}"] = {
            "value": item[appearance],
            "role": item["use"],
            "appearance": appearance,
        }

for item in brand["charts"]:
    for appearance in ("light", "navy", "deep"):
        tokens[f"{item['token']}-{appearance}"] = {
            "value": item[appearance]["color"],
            "role": f"Chart series {item['series']} of 3",
            "appearance": appearance,
        }

for item in brand["tags"]:
    for token, field in ((item["bgToken"], "bg"), (item["textToken"], "text")):
        for appearance in ("light", "navy", "deep"):
            tokens[f"{token}-{appearance}"] = {
                "value": item[appearance][field],
                "role": f"{item['role']} tag {'background' if field == 'bg' else 'text'}",
                "appearance": appearance,
            }

focus_ring = brand["focusRing"]
for appearance in ("light", "navy", "deep"):
    tokens[f"{focus_ring['token']}-{appearance}"] = {
        "value": focus_ring[appearance]["color"],
        "role": focus_ring["use"],
        "appearance": appearance,
    }
for field in ("width", "offset"):
    tokens[f"{focus_ring['token']}-{field}"] = {
        "value": focus_ring[field],
        "role": f"Strong focus ring {field}",
    }

for item in brand["syntax"]:
    tokens[item["css"]] = {
        "value": item["hex"],
        "role": item["token"],
        "appearance": "dark panel",
    }
for item in brand["syntaxLight"]["roles"]:
    tokens[item["token"]] = {
        "value": item["hex"],
        "role": item["role"],
        "appearance": "light panel",
    }

terminal = brand["terminal"]
tokens["--terminal-surface"] = {
    "value": terminal["surface"],
    "role": "Default terminal surface",
}
for item in terminal["ansi"]:
    tokens[f"--terminal-ansi-{item['slot']}"] = {
        "value": item["normal"],
        "role": item["name"],
    }
    tokens[f"--terminal-ansi-{item['slot'] + 8}"] = {
        "value": item["bright"],
        "role": f"bright {item['name']}",
    }
for item in terminal["chrome"]:
    tokens[f"--terminal-{token_slug(item['role'])}"] = {
        "value": item["hex"],
        "role": item["role"],
    }
tokens["--terminal-light-surface"] = {
    "value": brand["terminalLight"]["surface"],
    "role": "Optional light terminal surface",
}
for item in brand["terminalLight"]["ansi"]:
    tokens[f"--terminal-light-ansi-{item['slot']}"] = {
        "value": item["hex"],
        "role": item["name"],
    }
for name, value in brand["terminalLight"]["chrome"].items():
    tokens[f"--terminal-light-{token_slug(name)}"] = {"value": value, "role": name}

for index, value in enumerate(brand["spacing"]["steps"], 1):
    tokens[f"--space-{index}"] = {"value": f"{value}px", "role": "Spacing scale"}
for item in brand["radius"]:
    tokens[f"--radius-{item['name']}"] = {"value": item["value"], "role": item["use"]}
for item in brand["elevation"]:
    tokens[f"--{item['name']}"] = {"value": item["value"], "role": item["use"]}
    if "dark" in item:
        for appearance in ("light", "navy", "deep"):
            tokens[f"--{item['name']}-{appearance}"] = {
                "value": item["value" if appearance == "light" else "dark"],
                "role": item["use"],
                "appearance": appearance,
            }
for item in brand["motion"]["durations"]:
    tokens[f"--duration-{item['name']}"] = {"value": item["value"], "role": item["use"]}
for item in brand["motion"]["easing"]:
    tokens[f"--{item['name']}"] = {"value": item["value"], "role": item["use"]}
for item in brand["breakpoints"]:
    tokens[f"--breakpoint-{item['name']}"] = {
        "value": f"{item['value']}px",
        "role": item["use"],
    }

app = yaml.safe_load((ROOT / "src/data/app.yaml").read_text())
for name, value, role in app_rows(app):
    tokens[f"{app['prefix']}-{name}"] = {
        "value": value,
        "role": role,
        "appearance": "App design system, light and dark",
    }

manifest = {
    "schemaVersion": 1,
    "identity": "projectious.work brand",
    "version": version,
    "authority": {
        "documentation": "src/content/docs/",
        "structuredTokens": "src/data/brand.yaml",
        "appStructuredTokens": "src/data/app.yaml",
    },
    "boundaries": {
        "publicRoots": ["src/content/docs/", "src/static/downloads/", "CHANGELOG.md"],
        "excluded": ["archive/", ".git/", "input/", "public/"],
    },
    "resources": resources,
    "tokens": tokens,
    "terminology": brand["terminology"],
}

parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
output = ROOT / "src/static/downloads/brand-manifest.json"
rendered = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
if args.check:
    if not output.exists() or output.read_text() != rendered:
        raise SystemExit(
            "brand manifest is stale; run "
            "uv run --script scripts/build_brand_manifest.py"
        )
    count = len(manifest["resources"])
    print(f"  public brand manifest matches source data, {count} resources")
else:
    output.write_text(rendered)
    print(f"Wrote {output}")
