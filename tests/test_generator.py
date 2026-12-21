"""Tests for markdown generation."""
from datetime import datetime, timezone
from pathlib import Path

from open_source_radar_ai.generator import render_repo_page
from open_source_radar_ai.models import Repository


def make_repo(*, homepage_url: str | None = None) -> Repository:
    now = datetime(2026, 7, 20, tzinfo=timezone.utc)
    return Repository(
        id=1,
        name="r",
        full_name="o/r",
        html_url="https://github.com/o/r",
        description="d",
        stargazers_count=10,
        language="Go",
        topics=[],
        created_at=now,
        updated_at=now,
        owner_login="o",
        homepage_url=homepage_url,
    )


def test_render_repo_page_with_category():
    page = render_repo_page(make_repo(), "## What it does\nx", category="Developer Tools")
    assert "category: Developer Tools" in page
    assert "- **Category**: Developer Tools" in page


def test_render_repo_page_without_category_unchanged():
    page = render_repo_page(make_repo(), "body")
    assert "category:" not in page


def test_render_repo_page_links_distinct_http_homepage():
    page = render_repo_page(
        make_repo(homepage_url="https://project.example/"),
        "body",
    )
    assert (
        "- **Website**: [https://project.example/](https://project.example/)"
        in page
    )


def test_render_repo_page_omits_invalid_or_duplicate_homepage():
    invalid = render_repo_page(make_repo(homepage_url="javascript:alert(1)"), "body")
    duplicate = render_repo_page(
        make_repo(homepage_url="https://github.com/o/r/"),
        "body",
    )
    assert "- **Website**:" not in invalid
    assert "- **Website**:" not in duplicate


def test_archive_groups_by_month(tmp_path: Path):
    from open_source_radar_ai.generator import render_archive_page

    reports = tmp_path / "reports"
    reports.mkdir(parents=True)
    for d in ("2026-07-20", "2026-07-13", "2026-06-01"):
        (reports / f"{d}.md").write_text("x", encoding="utf-8")
    text = render_archive_page(tmp_path)
    assert "## July 2026" in text and "## June 2026" in text
    assert text.index("## July 2026") < text.index("## June 2026")


def test_social_draft_in_weekly_report():
    from datetime import date

    from open_source_radar_ai.generator import render_weekly_report_page

    page = render_weekly_report_page(
        [make_repo()],
        generated_on=date(2026, 7, 20),
        docs_dir=Path("docs"),
        site_url="https://example.com/",
    )
    assert '??? note "📣 Share this week\'s radar"' in page
    assert "https://example.com/reports/2026-07-20/" in page


def test_repo_page_absolutizes_relative_links():
    """Relative links from upstream READMEs would abort `mkdocs build --strict`."""
    body = (
        "See [v1.6.0](../../releases/tag/v1.6.0) and "
        "[docs](docs/setup.md#install) plus ![logo](./assets/logo.png)."
    )
    page = render_repo_page(make_repo(), body)
    assert "https://github.com/o/r/releases/tag/v1.6.0" in page
    assert "https://github.com/o/r/docs/setup.md#install" in page
    assert "https://github.com/o/r/assets/logo.png" in page
    assert "../" not in page


def test_repo_page_leaves_absolute_and_anchor_links_alone():
    body = (
        "[site](https://example.com/a) [mail](mailto:x@example.com) "
        "[toc](#overview) [t](https://example.com/b 'title')"
    )
    page = render_repo_page(make_repo(), body)
    assert "https://example.com/a" in page
    assert "mailto:x@example.com" in page
    assert "(#overview)" in page
    assert "(https://example.com/b 'title')" in page


def test_repo_page_absolutizes_reference_definitions():
    page = render_repo_page(make_repo(), "Text [ref].\n\n[ref]: ../CHANGELOG.md")
    assert "[ref]: https://github.com/o/r/CHANGELOG.md" in page
