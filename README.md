# Pahappa Programming Challenge Sprint 2026

## Team Name
Group 1

## Team Members
- Alexis Mupole

## Programming Languages Used
- **Layer A (Data Retrieval):** Bash + sshpass
- **Layer B (Data Processing):** Python 3
- **Layer C (Dashboard):** HTML, CSS, JavaScript (static)

## Project Structure
```
.
├── contacts.csv           # Original dataset (downloaded from server)
├── process_contacts.py    # Data processing script
├── output_group1.txt      # Processed output (text with messages)
├── output.json            # Processed output (JSON for dashboard)
├── dashboard.html         # Web dashboard
└── README.md              # This file
```

---

## How It Works

### Layer A - Server Access & Data Retrieval

1. Connected to the remote server using SSH:
   - **Host:** 172.234.124.169
   - **Username:** hackathon
   - **Password:** MtQ5p

2. Retrieved the dataset from `/opt/pahappa/challenge/contacts.csv`

3. Saved the data locally as `contacts.csv` (50 records)

### Layer B - Data Processing

The Python script (`process_contacts.py`) performs the following steps:

1. **Read CSV File**
   - Uses Python's `csv.DictReader` to parse contacts.csv
   
2. **Validation Logic**
   - **Phone validation:**
     - Must start with '256'
     - Must have exactly 12 digits
     - Must contain only numeric characters (0-9)
   - **Name validation:**
     - Name field must not be empty
   
3. **Deduplication**
   - Uses a Python `set` to track seen phone numbers
   - Keeps the first occurrence, skips subsequent duplicates
   
4. **Output Generation**
   - Writes personalized messages to `output_group1.txt`
   - Creates `output.json` with stats and messages for the dashboard

### Layer C - Web Dashboard

The dashboard (`dashboard.html`) works as follows:

1. **HTML Structure**
   - Header with title and team info
   - Statistics cards showing processing results
   - Table displaying all sent messages

2. **CSS Styling**
   - Dark theme with blue accents
   - Responsive grid layout for statistics
   - Clean table design with hover effects

3. **JavaScript**
   - Uses `fetch()` to load `output.json`
   - Dynamically populates statistics cards
   - Dynamically builds the messages table row by row

---

## How to Run

### Layer B - Data Processing
```bash
python3 process_contacts.py
```

### Layer C - Web Dashboard
```bash
python3 -m http.server 8000
```
Then open: http://localhost:8000/dashboard.html

---

## Output Summary

| Metric | Count |
|--------|-------|
| Total processed | 50 |
| Valid unique contacts | 33 |
| Messages sent | 33 |
| Duplicates ignored | 4 |
| Invalid numbers | 10 |
| Missing names | 3 |

---

## Validation Rules Applied

1. Phone must start with '256'
2. Phone must have exactly 12 digits
3. Phone must contain only numeric characters
4. Name field must not be empty
5. Duplicate phone numbers are removed (first occurrence kept)

---

## Files Explanation

| File | Description |
|------|-------------|
| `contacts.csv` | Raw data with 50 contacts (contains issues) |
| `process_contacts.py` | Python script that validates and processes data |
| `output_group1.txt` | Text file with personalized messages + summary |
| `output.json` | JSON format of processed data for dashboard |
| `dashboard.html` | Web interface displaying statistics and messages |
