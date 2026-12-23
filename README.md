# Netflix data cleaning and preparation

**Auspify Technologies Â· Data Analysis Using Python Â· Task 1**  
Praveen Kumar M

This project prepares the supplied catalogue for analysis. It keeps the original CSV intact, exports a clean copy and shows which records were removed. Open [the Tamil walkthrough](START_HERE_TA.md) for a guided first run.

![Cleaning report with all four pairs of matching records](output/quality_report.svg)

## Run in VS Code

Extract the ZIP first. In VS Code, choose **File â†’ Open Folder** and select the folder that contains `task1.py`. Open **Terminal â†’ New Terminal**. Use Python 3.10 or newer. The project was tested with Python 3.12 and pandas 2.2.3.

**Windows Â· PowerShell or Command Prompt**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe task1.py
```

If `py` is unavailable and `python --version` shows Python 3.10 or newer, use `python -m venv .venv` for the first command. The commands use the virtual environment directly, so no activation step is needed.

**macOS or Linux**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python task1.py
```

For a later run, repeat only the last command. To use VS Code's Run button, install Microsoft's Python extension and choose the interpreter inside `.venv` from **Python: Select Interpreter**.

## Check the results

| File | What to check |
| --- | --- |
| `data/Dataset.csv` | The unmodified source has 8,790 rows and 10 columns. |
| `output/netflix_cleaned.csv` | The export has 8,786 rows and all 10 original columns. It contains 6,123 movies and 2,663 TV shows. |
| `output/duplicate_log.csv` | The four extra rows are listed with the ID of the row kept for each one. |
| `output/quality_report.svg` | Open in a browser to see the current report. The script recreates it on every run. |
| `output/quality_report.svg` | A screenshot of the rendered report for the supplied data. It is a fixed reference image. |

`task1.py` contains the cleaning steps. `report.py` fills `report_template.svg.txt` with the latest results. Only pandas needs to be installed.

## Why four rows were removed

All 8,790 original IDs are different. Comparing entire rows therefore finds zero copies. Comparing the other nine fields finds three pairs before cleaning. The title of record `s6530` has an extra non-breaking space after â€œConsequencesâ€. Removing that space reveals a fourth match with `s3372`.

The script keeps the first row only when **all nine non-ID fields** match after cleaning. This rule defines a duplicate for this project. It keeps records with the same title if other details differ. The log preserves both IDs in case the source treats them as separate listings.

## Other cleaning decisions

- The source has no empty cells, but 2,588 director entries and 287 country entries contain `Not Given`. The script marks unavailable metadata as `Unknown`. One removed TV show copy also lacks a director, leaving 2,587 unknown directors and 287 unknown countries.
- Fourteen titles contained repeated spaces, hidden characters or a line break. The script cleans spacing and preserves spelling. It keeps `Unknown` as the film title for ID `s1468`.
- Dates such as `9/25/2021` become `2021-09-25`. Date-like film titles such as `22-Jul` remain text. When importing into a spreadsheet, set the title column to text.
- The script standardizes country names, content types and rating codes. It keeps the rating `NR` as supplied. Movie durations use minutes and TV show durations use seasons.
- If two different entries have the same ID or a required field is invalid, inspect the input before running again. The script checks these conditions before writing the output.

For later analysis, separate the unknown-country group when ranking countries. The data describes catalogue entries. It does not contain viewing figures.

## Reproduce the checks

From the project folder, run the command for your system.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

```bash
.venv/bin/python -m unittest discover -s tests -v
```

The seven tests cover row totals, logged pairs, missing values, valid repeated titles, formatting, conflicting IDs and invalid dates. The expected totals apply to the original assignment file.

## Source

Auspify Technologies supplied [the task description and Dataset.csv](https://drive.google.com/drive/folders/1mJmGbrwELT6iUBrdiP_xHb_yANMI6OZg). This ZIP includes the input for local practice. The Git ignore rules leave the full input and cleaned CSV out of new commits by default. If using a code-only checkout, save the supplied file at `data/Dataset.csv` before running.

