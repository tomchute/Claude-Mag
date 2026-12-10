"""Load sources.yaml."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .util import issue_title

ROOT = Path(__file__).resolve().parent.parent


@dataclass
class Feed:
    name: str
    url: str


@dataclass
class Section:
    id: str
    title: str
    feeds: list[Feed] = field(default_factory=list)


@dataclass
class Config:
    title_format: str
    lookback_days: int
    max_per_feed: int
    sections: list[Section]
    gmail_label: str | None
    gmail_section: str
    gmail_route: dict[str, str]
    classics_section: Section
    cover_subtitle: str = ""
    gmail_exclude: tuple[str, ...] = ()
    bookclub_title_format: str = "{num} · Claude Mag Book Club · {year}"
    bookclub_cover_subtitle: str = "Reading companions"
    journal_title_format: str = "CM Monthly Journal - {MON} {year}"
    journal_cover_subtitle: str = "Questions to sit with"

    def edition_title(self, issue: str, edition: str = "magazine") -> str:
        """Kindle title for an issue of the given edition (magazine, bookclub or journal)."""
        fmt = {"bookclub": self.bookclub_title_format, "journal": self.journal_title_format}.get(edition, self.title_format)
        return issue_title(fmt, issue)

    def edition_subtitle(self, edition: str = "magazine") -> str:
        return {"bookclub": self.bookclub_cover_subtitle, "journal": self.journal_cover_subtitle}.get(edition, self.cover_subtitle)

    def email_excluded(self, sender: str) -> bool:
        """True when a labelled email's sender matches a `gmail.exclude` entry."""
        sender = sender.lower()
        return any(key in sender for key in self.gmail_exclude)

    def section(self, sid: str) -> Section:
        if sid == self.classics_section.id:
            return self.classics_section
        for s in self.sections:
            if s.id == sid:
                return s
        raise KeyError(f"unknown section {sid!r}")

    def email_section(self, sender: str) -> str:
        """Section for a labelled email: first `gmail.route` key found in the sender, else the default."""
        sender = sender.lower()
        for key, section in self.gmail_route.items():
            if key in sender:
                return section
        return self.gmail_section

    @property
    def all_sections(self) -> list[Section]:
        return [*self.sections, self.classics_section]


def load(path: Path | None = None) -> Config:
    data = yaml.safe_load((path or ROOT / "sources.yaml").read_text())
    sections = [
        Section(s["id"], s["title"], [Feed(f["name"], f["url"]) for f in s.get("feeds") or []])
        for s in data["sections"]
    ]
    gmail = data.get("gmail") or {}
    classics = data.get("classics") or {}
    return Config(
        title_format=data.get("title_format", "{num} · Claude Mag · {year}"),
        lookback_days=int(data.get("lookback_days", 8)),
        max_per_feed=int(data.get("max_per_feed", 6)),
        sections=sections,
        gmail_label=gmail.get("label"),
        gmail_section=gmail.get("section", sections[0].id if sections else "substack"),
        gmail_route={str(k).lower(): v for k, v in (gmail.get("route") or {}).items()},
        classics_section=Section(classics.get("id", "classics"), classics.get("title", "From the Shelf")),
        cover_subtitle=str(data.get("cover_subtitle") or ""),
        gmail_exclude=tuple(str(k).lower() for k in (gmail.get("exclude") or [])),
        bookclub_title_format=(data.get("bookclub") or {}).get("title_format", "{num} · Claude Mag Book Club · {year}"),
        bookclub_cover_subtitle=(data.get("bookclub") or {}).get("cover_subtitle", "Reading companions"),
        journal_title_format=(data.get("journal") or {}).get("title_format", "CM Monthly Journal - {MON} {year}"),
        journal_cover_subtitle=(data.get("journal") or {}).get("cover_subtitle", "Questions to sit with"),
    )
