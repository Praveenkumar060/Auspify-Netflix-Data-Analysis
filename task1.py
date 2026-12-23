"""Auspify Task 1 | Clean the supplied Netflix catalogue with pandas."""

from pathlib import Path

import pandas as pd

from report import write_report

# Use the script's folder so the Run button and the terminal use the same files.
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "Dataset.csv"
OUTPUT = ROOT / "output"
COLUMNS = [
    "show_id", "type", "title", "director", "country", "date_added",
    "release_year", "rating", "duration", "listed_in",
]
CONTENT = [name for name in COLUMNS if name != "show_id"]


def clean_catalogue(raw):
    """Return the cleaned data, a log of removed copies and a count of title fixes."""
    # 1. Check that the input is the expected file before changing anything.
    if set(raw.columns) != set(COLUMNS) or raw.empty:
        raise ValueError("Use the original 10-column Dataset.csv from the task folder.")
    df = raw[COLUMNS].copy()

    # 2. Fix hidden spaces, newlines inside titles and accidental double spaces.
    for column in COLUMNS:
        text = df[column].astype("string").fillna("")
        text = text.str.replace("\u200b", "", regex=False)
        df[column] = text.str.replace(r"\s+", " ", regex=True).str.strip()
    title_fixes = int(df["title"].ne(raw["title"]).sum())

    # 3. Only replace missing metadata. 'Unknown' is also a real film title.
    for column in ["director", "country", "rating"]:
        missing = df[column].str.lower().isin(["", "not given", "n/a", "null", "unknown"])
        df.loc[missing, column] = "Unknown"

    # 4. Standardize labels and dates. Keep the two duration units separate.
    df["country"] = df["country"].str.title()
    df["rating"] = df["rating"].str.upper().replace({"UNKNOWN": "Unknown"})
    df["type"] = df["type"].str.lower().map({"movie": "Movie", "tv show": "TV Show"})
    dates = pd.to_datetime(df["date_added"], format="%m/%d/%Y", errors="raise")
    df["date_added"] = dates.dt.strftime("%Y-%m-%d")
    if not df["release_year"].str.fullmatch(r"[0-9]{4}").all():
        raise ValueError("A release year needs review. Expect four digits.")
    df["release_year"] = df["release_year"].astype(int)

    # 5. Stop on invalid required fields or conflicting records with the same ID.
    if df.isna().any().any() or df.eq("").any().any():
        raise ValueError("Check for an empty required field or an unexpected content type.")
    if df.drop_duplicates()["show_id"].duplicated().any():
        raise ValueError("Different records share a show_id. Review the source file.")

    # 6. Two different IDs can describe the same record. Compare all nine fields.
    #    The first occurrence stays. The log shows both IDs for each match.
    repeated = df.duplicated(subset=CONTENT, keep="first")
    cleaned = df.loc[~repeated].copy()
    lookup = cleaned.rename(columns={"show_id": "kept_show_id"})
    removed = df.loc[repeated].merge(lookup, on=CONTENT, validate="many_to_one")
    removed = removed.rename(columns={"show_id": "removed_show_id"})
    removed = removed[["removed_show_id", "kept_show_id"] + CONTENT]
    if len(cleaned) + len(removed) != len(raw):
        raise ValueError("The row counts do not balance. Check the duplicate log.")
    return cleaned, removed, title_fixes


def main():
    # Read values as text so titles and IDs are not interpreted as dates or numbers.
    raw = pd.read_csv(SOURCE, dtype="string", keep_default_na=False, encoding="utf-8-sig")
    cleaned, removed, title_fixes = clean_catalogue(raw)

    # 7. Save new files. The input stays unchanged.
    OUTPUT.mkdir(exist_ok=True)
    cleaned.to_csv(OUTPUT / "netflix_cleaned.csv", index=False, encoding="utf-8-sig")
    removed.to_csv(OUTPUT / "duplicate_log.csv", index=False, encoding="utf-8-sig")
    write_report(OUTPUT / "quality_report.svg", raw, cleaned, removed, title_fixes)

    print("NETFLIX  |  Task 1 - Data cleaning and preparation")
    print(f"Input                  {len(raw):,} rows x {len(raw.columns)} columns")
    print(f"Full-row duplicates    {raw.duplicated().sum():,}")
    print(f"Repeated content       {len(removed):,} extra rows removed")
    print(f"Title spacing fixed    {title_fixes:,}")
    print(f"Output                 {len(cleaned):,} rows x {len(cleaned.columns)} columns")
    print(f"Movies                 {cleaned['type'].eq('Movie').sum():,}")
    print(f"TV shows               {cleaned['type'].eq('TV Show').sum():,}")
    print(f"Unknown directors      {cleaned['director'].eq('Unknown').sum():,}")
    print(f"Unknown countries      {cleaned['country'].eq('Unknown').sum():,}")
    print("Saved  output/netflix_cleaned.csv")
    print("       output/duplicate_log.csv")
    print("       output/quality_report.svg")


if __name__ == "__main__":
    main()
