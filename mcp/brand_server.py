#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp[cli]>=1.13,<2"]
# ///
"""Read-only projectious.work brand contract MCP server."""
from __future__ import annotations

import json
import re
from pathlib import Path

from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "src/static/downloads/brand-manifest.json"
MANIFEST = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
VERSION = MANIFEST["version"]
RESOURCES = {item["id"]: item for item in MANIFEST["resources"]}
TERMINOLOGY = MANIFEST["terminology"]
MAX_TEXT_LENGTH = 100_000
READ_ONLY = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=True,
    openWorldHint=False,
)
server = FastMCP("projectious-work-brand")


def _require_version(version: str) -> None:
    if version != VERSION:
        raise ValueError(f"unknown brand version: {version}")


def _term_rules() -> list[dict]:
    """Flatten the contract into one rule per term to look for."""
    rules = [
        {
            "found": wrong,
            "rule": "preferred",
            "reason": item["reason"],
            "instead": item["term"],
            "caseSensitive": item.get("caseSensitive", False),
        }
        for item in TERMINOLOGY["preferred"]
        for wrong in item["replaces"]
    ]
    rules += [
        {
            "found": wrong,
            "rule": "banned",
            "category": item["category"],
            "reason": item["reason"],
            "instead": item["instead"],
            "caseSensitive": False,
            **({"unless": item["unless"]} if "unless" in item else {}),
        }
        for item in TERMINOLOGY["banned"]
        for wrong in [item["term"], *item["variants"]]
    ]
    # Longest first, so "Projectious.work" is not also reported as "Projectious".
    return sorted(rules, key=lambda rule: -len(rule["found"]))


TERM_RULES = [
    (
        # Any run of whitespace counts as a space, so a wrapped line still matches.
        re.compile(
            r"(?<![\w-])"
            + r"\s+".join(re.escape(word) for word in rule["found"].split())
            + r"(?![\w-])",
            0 if rule.pop("caseSensitive") else re.IGNORECASE,
        ),
        rule,
    )
    for rule in _term_rules()
]


def _public_file(resource_id: str) -> Path:
    item = RESOURCES.get(resource_id)
    if not item:
        raise ValueError(f"unknown resource: {resource_id}")
    path = (ROOT / item["path"]).resolve()
    allowed = [
        (ROOT / prefix).resolve()
        for prefix in MANIFEST["boundaries"]["publicRoots"]
    ]
    if not any(path == base or base in path.parents for base in allowed):
        raise ValueError("resource is outside the public contract")
    if path.is_symlink() or not path.is_file():
        raise ValueError("resource is unavailable")
    return path


@server.resource("brand://{version}/{resource_id}")
def read_brand_resource(version: str, resource_id: str) -> str:
    """Read an allowlisted normative source or generated download."""
    _require_version(version)
    return _public_file(resource_id).read_text(encoding="utf-8")


@server.tool(annotations=READ_ONLY)
def lookup_token(name: str, version: str = VERSION) -> dict:
    """Return the exact value and role for a named public token."""
    _require_version(version)
    token = MANIFEST["tokens"].get(name)
    if token is None:
        raise ValueError(f"unknown token: {name}")
    return {"name": name, "version": version, **token}


@server.tool(annotations=READ_ONLY)
def explain_token_role(name: str, version: str = VERSION) -> dict:
    """Explain the semantic role and appearance of a named token."""
    result = lookup_token(name, version)
    return {
        "name": name,
        "version": version,
        "role": result["role"],
        "appearance": result.get("appearance", "appearance-independent"),
        "value": result["value"],
    }


@server.tool(annotations=READ_ONLY)
def discover_assets(
    kind: str | None = None,
    version: str = VERSION,
) -> list[dict]:
    """List allowlisted resources, optionally filtered by resource kind."""
    _require_version(version)
    allowed_kinds = {"normative", "download", "example"}
    if kind is not None and kind not in allowed_kinds:
        raise ValueError(f"unknown resource kind: {kind}")
    return [
        {"id": item["id"], "kind": item["kind"], "version": version}
        for item in MANIFEST["resources"]
        if kind is None or item["kind"] == kind
    ]


@server.tool(annotations=READ_ONLY)
def lookup_provenance(asset_id: str, version: str = VERSION) -> dict:
    """Locate provenance guidance for an allowlisted public asset."""
    _require_version(version)
    if asset_id not in RESOURCES:
        raise ValueError(f"unknown asset: {asset_id}")
    return {
        "asset": asset_id,
        "version": version,
        "provenanceResource": f"brand://{version}/provenance",
    }


@server.tool(annotations=READ_ONLY)
def validate_token_reference(reference: str, version: str = VERSION) -> dict:
    """Validate a supplied token name without reading arbitrary input paths."""
    _require_version(version)
    token = MANIFEST["tokens"].get(reference)
    return {
        "reference": reference,
        "version": version,
        "valid": token is not None,
        "value": token["value"] if token else None,
    }


@server.tool(annotations=READ_ONLY)
def lookup_term(term: str, version: str = VERSION) -> dict:
    """Return the glossary entry and the writing rules for one term."""
    _require_version(version)
    wanted = term.strip().casefold()
    definition = next(
        (
            item["definition"]
            for item in TERMINOLOGY["glossary"]
            if item["term"].casefold() == wanted
        ),
        None,
    )
    preferred = [
        item
        for item in TERMINOLOGY["preferred"]
        if wanted in (word.casefold() for word in [item["term"], *item["replaces"]])
    ]
    banned = [
        item
        for item in TERMINOLOGY["banned"]
        if wanted in (word.casefold() for word in [item["term"], *item["variants"]])
    ]
    return {
        "term": term,
        "version": version,
        "known": bool(definition or preferred or banned),
        "definition": definition,
        "preferred": preferred,
        "banned": banned,
    }


@server.tool(annotations=READ_ONLY)
def check_text(text: str, version: str = VERSION) -> dict:
    """Find replaced and banned terms in a draft. The text is not stored."""
    _require_version(version)
    if len(text) > MAX_TEXT_LENGTH:
        raise ValueError(f"text is longer than {MAX_TEXT_LENGTH} characters")
    findings: list[dict] = []
    taken: list[tuple[int, int]] = []
    for pattern, rule in TERM_RULES:
        for match in pattern.finditer(text):
            start, end = match.span()
            if any(start < other_end and end > other for other, other_end in taken):
                continue
            taken.append((start, end))
            findings.append(
                {
                    **rule,
                    "found": match.group(0),
                    "line": text.count("\n", 0, start) + 1,
                    "column": start - (text.rfind("\n", 0, start) + 1) + 1,
                }
            )
    findings.sort(key=lambda item: (item["line"], item["column"]))
    return {"version": version, "clean": not findings, "findings": findings}


if __name__ == "__main__":
    server.run(transport="stdio")
