"""Create a scalable one-page quality report. No plotting packages are needed."""

from html import escape
from pathlib import Path
from string import Template


def write_report(path, raw, clean, removed, title_fixes):
    template = Template(Path(__file__).with_name("report_template.svg.txt").read_text(encoding="utf-8"))
    rows = []
    for i, row in enumerate(removed.itertuples()):
        y = 458 + 43 * i
        items = [
            f'<text x="68" y="{y}" font-weight="bold">{escape(str(row.title))}</text>',
            f'<text x="457" y="{y}">{escape(str(row.type))}</text>',
            f'<text x="701" y="{y}" fill="#087863">{escape(str(row.kept_show_id))}</text>',
            f'<text x="928" y="{y}">{escape(str(row.removed_show_id))}</text>',
            f'<path d="M50 {y+15}h1020" stroke="#d7e1e5"/>',
        ]
        rows.extend(items)
    if not rows:
        rows.append('<text x="68" y="458">No repeated content found.</text>')

    # Calculate percentages after removing duplicates. One full bar represents 100%.
    n = len(clean)
    directors = int(clean["director"].eq("Unknown").sum())
    countries = int(clean["country"].eq("Unknown").sum())
    movies = int(clean["type"].eq("Movie").sum())
    base = 460 + 43 * max(1, len(removed))
    svg = template.substitute(
        height=base + 306, bottom=base, footer=base + 249,
        raw_rows=f"{len(raw):,}", clean_rows=f"{n:,}", removed_rows=f"{len(removed):,}",
        columns=len(clean.columns), full_copies=f"{raw.duplicated().sum():,}",
        movies=f"{movies:,}", series=f"{n - movies:,}", fixed=f"{title_fixes:,}",
        ids=f"{clean['show_id'].nunique():,}",
        director_count=f"{directors:,}", director_pct=f"{directors / n:.1%}",
        director_width=f"{480 * directors / n:.2f}",
        country_count=f"{countries:,}", country_pct=f"{countries / n:.1%}",
        country_width=f"{480 * countries / n:.2f}",
        example_in=escape(str(raw.iloc[0]["date_added"])),
        example_out=escape(str(clean.iloc[0]["date_added"])),
        rows="\n".join(rows),
    )
    path.write_text(svg, encoding="utf-8")
