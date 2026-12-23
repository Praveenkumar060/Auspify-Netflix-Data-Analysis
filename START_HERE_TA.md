# Task 1 · VS Code-ல் முதல் முறை run செய்வது எப்படி?

**நோக்கம்** — Netflix பட்டியலில் உள்ள பிழைகளைச் சரிசெய்து, அடுத்த analysis-க்குப் பயன்படும் வகையில் ஒரு புதிய CSV file உருவாக்குவது.

## 1. Project-ஐத் திறக்கவும்

1. ZIP file மீது right-click செய்து **Extract All** கொடுங்கள்.
2. VS Code-ல் **File → Open Folder** வழியாக `task1.py` இருக்கும் folder-ஐத் தேர்வு செய்யுங்கள். இடதுபுறம் `data`, `output`, `task1.py` ஆகியவை தெரிய வேண்டும்.
3. **Terminal → New Terminal** திறக்கவும். Windows-ல் `py --version` என்று type செய்து Enter அழுத்துங்கள். Python 3.10 அல்லது அதற்கு மேல் இருந்தால் அடுத்த படிக்குச் செல்லலாம்.
4. `py` வேலை செய்யவில்லை என்றால் `python --version` முயற்சி செய்யுங்கள். இரண்டுமே வேலை செய்யவில்லை என்றால் [Python](https://www.python.org/downloads/) நிறுவி VS Code-ஐ மீண்டும் திறக்கவும். VS Code Extensions பகுதியில் Microsoft வெளியிட்ட Python extension-ஐ நிறுவலாம்.

## 2. Windows terminal-ல் இந்த மூன்று commands-ஐ ஒவ்வொன்றாக இயக்கவும்

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe task1.py
```

- முதல் command இந்த project-க்குத் தனியாக ஒரு Python environment உருவாக்கும். `py` செயல்படாவிட்டால் முதல் வரியில் `python -m venv .venv` பயன்படுத்தலாம்.
- இரண்டாவது command, CSV file-ஐப் படிக்கவும் மாற்றவும் உதவும் pandas package-ஐ நிறுவும். இதற்கு இணையம் தேவைப்படும்.
- மூன்றாவது command தான் நம் code-ஐ இயக்கும். அடுத்த முறை இதை மட்டும் run செய்தால் போதும்.

Mac அல்லது Linux பயன்படுத்தினால் [README](README.md) உள்ள commands-ஐப் பயன்படுத்துங்கள்.

## 3. Code எப்படி வேலை செய்கிறது?

| Code | எளிய விளக்கம் |
| --- | --- |
| `pd.read_csv(...)` | CSV file-ஐ எடுத்து rows, columns கொண்ட அட்டவணையாக மாற்றும். இதை DataFrame என்போம். |
| `raw[COLUMNS].copy()` | Original data-வின் நகலை உருவாக்கும். மாற்றங்களை அந்த நகலில் செய்கிறோம். |
| `str.replace(...)`, `str.strip()` | தேவையில்லாத இடைவெளிகள் மற்றும் மறைந்துள்ள சில எழுத்துகளை நீக்கும். |
| `df.loc[missing, column]` | தேர்ந்தெடுத்த இடங்களில் மட்டும் விடுபட்ட விவரங்களை `Unknown` என்று குறிக்கும். |
| `pd.to_datetime(...)` | `9/25/2021` போன்ற தேதிகளைச் சரியாகப் படிக்கும். `strftime` அதை `2021-09-25` என்று எழுதும். |
| `df.duplicated(subset=CONTENT, keep="first")` | ID தவிர மற்ற ஒன்பது விவரங்களும் மீண்டும் வந்தால், முதல் பதிவுக்கு அடுத்த நகல்களை அடையாளம் காணும். |
| `df.loc[~repeated]` | நகல் என்று குறிக்கப்படாத பதிவுகளைத் தேர்ந்தெடுக்கும். |
| `to_csv(..., index=False)` | கூடுதல் row number column சேர்க்காமல் CSV file-ஐ சேமிக்கும். |

### ஒரே ஒரு உதாரணம்

`data/Dataset.csv` file-ல் `s3372` மற்றும் `s6530` என்ற இரண்டு IDs-ஐத் தேடிப் பாருங்கள். இரண்டிலும் படத்தின் பெயர் **Consequences**. இரண்டாவது பெயரின் முடிவில் ஒரு மறைந்த space உள்ளது. அதை நீக்கியதும் ID தவிர ஒன்பது விவரங்களும் பொருந்தும். அதனால் `s3372` தக்கவைக்கப்பட்டது. `s6530` நீக்கப்பட்ட விவரத்தை `output/duplicate_log.csv` file-ல் பார்க்கலாம்.

## 4. சரியான output வந்ததா?

- Input — 8,790 rows × 10 columns
- Output — 8,786 rows × 10 columns
- Movies — 6,123. TV shows — 2,663.
- `output/quality_report.svg` file-ஐ browser-ல் திறந்து பாருங்கள். `screenshots/task1_report.png` உடன் ஒப்பிடுங்கள்.

### நீங்களே முயற்சி செய்யுங்கள்

`task1.py` file-ல் `main()` function உள்ளே, `cleaned, removed, title_fixes = clean_catalogue(raw)` என்ற வரிக்கு அடுத்த வரியில் இதை நான்கு space இடைவெளியுடன் சேர்க்கவும்.

```python
    print(cleaned["type"].value_counts())
```

Save செய்து மீண்டும் run செய்யுங்கள். இது ஒவ்வொரு வகையிலும் எத்தனை பதிவுகள் உள்ளன என்று எண்ணும். இரண்டு எண்ணிக்கைகளையும் கூட்டினால் 8,786 வர வேண்டும். அதுவே அடுத்த task-க்கான முதல் கணக்கு.

## 5. Submission-க்கு முன்

உங்கள் terminal-ல் code run ஆனதும் Windows-ல் **Win + Shift + S** அழுத்தி code மற்றும் output தெரியும் வகையில் screenshot எடுங்கள். உங்கள் பெயர் தவிர வேறு தனிப்பட்ட தகவல்கள் தெரிந்தால் அவற்றைத் தவிர்த்து capture செய்யுங்கள். படத்தை `screenshots` folder-ல் சேமிக்கவும். ஒவ்வொரு மாற்றத்துக்குமான காரணத்தை உங்கள் சொந்த வார்த்தைகளில் சொல்லிப் பழகுங்கள்.

### Interview-ல் கேட்கக்கூடிய கேள்வி

**Full-row duplicates 0 என்றால் எப்படி 4 rows நீக்கினீர்கள்?**

“Each record had a different show ID. I cleaned the text and compared the other nine fields. Four records matched earlier entries, so I kept the first entry in each pair and logged the removed IDs.”
