"""Read-only access to the released brand contract, without any MCP code.

The generated manifest is the only source. Paths outside its allowlist cannot
be reached, and nothing here writes a file.
"""

from __future__ import annotations

import difflib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal, TypedDict

ResourceKind = Literal["normative", "download", "example"]

MAX_TEXT_LENGTH = 100_000
MAX_FINDINGS = 100
MAX_SUGGESTIONS = 5
MIME_TYPES = {
    ".md": "text/markdown",
    ".json": "application/json",
    ".css": "text/css",
    ".js": "text/javascript",
}


class ContractError(ValueError):
    """A request the caller can correct. The message says how."""


@dataclass(frozen=True)
class TokenAnswer:
    """The answer to a token lookup."""

    name: str
    found: bool
    value: str | None = None
    role: str | None = None
    appearance: str | None = None
    suggestions: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class ResourceEntry:
    """One public document, example, or download."""

    id: str
    kind: ResourceKind
    uri: str


@dataclass(frozen=True)
class TermAnswer:
    """The answer to a term lookup."""

    term: str
    found: bool
    definition: str | None = None
    write_instead: str | None = None
    status: Literal["preferred", "replaced", "banned", "defined", "unknown"] = "unknown"
    reason: str | None = None
    exception: str | None = None


class TermRule(TypedDict):
    """One term to look for in a draft."""

    term: str
    status: Literal["replaced", "banned"]
    reason: str
    instead: str
    exception: str | None
    case_sensitive: bool


@dataclass(frozen=True)
class Finding:
    """One replaced or banned term in a draft. Line and column start at 1."""

    text: str
    status: Literal["replaced", "banned"]
    line: int
    column: int
    reason: str
    instead: str
    exception: str | None


@dataclass(frozen=True)
class TextCheck:
    """All findings in a draft, cut after MAX_FINDINGS."""

    clean: bool
    total: int
    truncated: bool
    findings: list[Finding]


class BrandContract:
    """The brand contract of one checked-out release."""

    def __init__(self, root: Path) -> None:
        """Load the generated manifest below the repository root."""
        self._root = root
        path = root / "src/static/downloads/brand-manifest.json"
        # Any: the manifest is generated and checked in this repository.
        manifest: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
        self.version: str = manifest["version"]
        self._tokens: dict[str, dict[str, str]] = manifest["tokens"]
        self._paths: dict[str, str] = {
            item["id"]: item["path"] for item in manifest["resources"]
        }
        self._kinds: dict[str, ResourceKind] = {
            item["id"]: item["kind"] for item in manifest["resources"]
        }
        self._public = [
            (root / prefix).resolve()
            for prefix in manifest["boundaries"]["publicRoots"]
        ]
        self._terminology: dict[str, list[dict[str, Any]]] = manifest["terminology"]
        self._patterns = [(_pattern(rule), rule) for rule in _rules(self._terminology)]

    def lookup_token(self, name: str) -> TokenAnswer:
        """Return a token, or the closest names when it does not exist."""
        token = self._tokens.get(name)
        if token is None:
            close = difflib.get_close_matches(
                name[:200], self._tokens, n=MAX_SUGGESTIONS
            )
            return TokenAnswer(name=name[:200], found=False, suggestions=close)
        return TokenAnswer(
            name=name,
            found=True,
            value=token["value"],
            role=token["role"],
            appearance=token.get("appearance"),
        )

    def list_resources(self, kind: ResourceKind | None = None) -> list[ResourceEntry]:
        """List the public resources, optionally of one kind."""
        return [
            ResourceEntry(id=key, kind=value, uri=f"brand://{self.version}/{key}")
            for key, value in self._kinds.items()
            if kind is None or value == kind
        ]

    def read_resource(self, version: str, resource_id: str) -> str:
        """Return the text of an allowlisted resource."""
        if version != self.version:
            raise ContractError(
                f"unknown brand version {version[:40]!r}; "
                f"this checkout serves {self.version}"
            )
        relative = self._paths.get(resource_id)
        if relative is None:
            raise ContractError(
                f"unknown resource {resource_id[:80]!r}; "
                f"use one of: {', '.join(self._paths)}"
            )
        listed = self._root / relative
        path = listed.resolve()
        inside = any(path == base or base in path.parents for base in self._public)
        if listed.is_symlink() or not inside or not path.is_file():
            raise ContractError(
                f"resource {resource_id!r} is not available in this checkout"
            )
        return path.read_text(encoding="utf-8")

    def mime_type(self, resource_id: str) -> str:
        """Return the media type of a public resource."""
        return MIME_TYPES.get(Path(self._paths[resource_id]).suffix, "text/plain")

    def lookup_term(self, term: str) -> TermAnswer:
        """Return the definition and the writing rule for one term."""
        wanted = term.strip()
        folded = wanted.casefold()
        definition = next(
            (
                item["definition"]
                for item in self._terminology["glossary"]
                if item["term"].casefold() == folded
            ),
            None,
        )
        rule = next(
            (
                rule
                for _, rule in self._patterns
                if rule["term"] == wanted
                or (not rule["case_sensitive"] and rule["term"].casefold() == folded)
            ),
            None,
        )
        if rule is not None:
            return TermAnswer(
                term=wanted,
                found=True,
                definition=definition,
                status=rule["status"],
                write_instead=rule["instead"],
                reason=rule["reason"],
                exception=rule["exception"],
            )
        preferred = next(
            (
                item
                for item in self._terminology["preferred"]
                if item["term"].casefold() == folded
            ),
            None,
        )
        if preferred is not None:
            return TermAnswer(
                term=wanted,
                found=True,
                definition=definition,
                status="preferred",
                write_instead=preferred["term"],
                reason=preferred["reason"],
            )
        if definition is not None:
            return TermAnswer(
                term=wanted, found=True, definition=definition, status="defined"
            )
        return TermAnswer(term=wanted[:200], found=False)

    def check_text(self, text: str) -> TextCheck:
        """Find replaced and banned terms in a draft."""
        if len(text) > MAX_TEXT_LENGTH:
            raise ContractError(
                f"text has {len(text)} characters, the limit is {MAX_TEXT_LENGTH}; "
                "send it in parts"
            )
        taken: dict[int, tuple[int, TermRule]] = {}
        covered = bytearray(len(text))
        for pattern, rule in self._patterns:
            for match in pattern.finditer(text):
                start, end = match.span()
                if any(covered[start:end]):
                    continue
                covered[start:end] = b"\x01" * (end - start)
                taken[start] = (end, rule)
        findings = [
            Finding(
                text=text[start:end],
                status=rule["status"],
                line=text.count("\n", 0, start) + 1,
                column=start - text.rfind("\n", 0, start),
                reason=rule["reason"],
                instead=rule["instead"],
                exception=rule["exception"],
            )
            for start, (end, rule) in sorted(taken.items())[:MAX_FINDINGS]
        ]
        return TextCheck(
            clean=not taken,
            total=len(taken),
            truncated=len(taken) > MAX_FINDINGS,
            findings=findings,
        )


def _rules(terminology: dict[str, list[dict[str, Any]]]) -> list[TermRule]:
    """Flatten the terminology into one rule per term, longest first.

    The order keeps "Projectious.work" from also being reported as "Projectious".
    """
    rules = [
        TermRule(
            term=term,
            status="replaced",
            reason=item["reason"],
            instead=item["term"],
            exception=None,
            case_sensitive=item.get("caseSensitive", False),
        )
        for item in terminology["preferred"]
        for term in item["replaces"]
    ]
    rules += [
        TermRule(
            term=term,
            status="banned",
            reason=item["reason"],
            instead=item["instead"],
            exception=item.get("unless"),
            case_sensitive=False,
        )
        for item in terminology["banned"]
        for term in [item["term"], *item["variants"]]
    ]
    return sorted(rules, key=lambda rule: -len(rule["term"]))


def _pattern(rule: TermRule) -> re.Pattern[str]:
    """Match the term between word boundaries, also across a line break."""
    words = r"\s+".join(re.escape(word) for word in rule["term"].split())
    flags = 0 if rule["case_sensitive"] else re.IGNORECASE
    return re.compile(rf"(?<![\w-]){words}(?![\w-])", flags)
