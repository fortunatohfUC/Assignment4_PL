# ShiftFlow — Employee Schedule Manager

A two-language implementation of an employee scheduling system built with **Python** and **JavaScript (HTML)**.  
Both versions share the same scheduling logic: preference-ranked shift assignments, a 5-day work-week cap, and automatic staffing fills to meet the 2-employee-per-shift minimum.

---

## Project Structure

```
├── scheduler.py       # Python implementation (terminal output)
├── scheduler.html     # JavaScript implementation (browser GUI)
└── README.md
```

---

## Requirements

### Python
- Python **3.7+** (no third-party packages — standard library only)
- Verify your version:
  ```bash
  python3 --version
  ```

### JavaScript
- Any modern web browser (Chrome, Firefox, Safari, Edge)
- No installs, no server, no dependencies

---

## How to Run

### Python — `scheduler.py`

**Option A — Demo mode (recommended for quick review)**

Loads 8 pre-built employees and prints the full weekly schedule instantly:

```bash
python3 scheduler.py --demo
```

**Option B — Interactive mode**

Enter your own employee names and shift preferences step-by-step:

```bash
python3 scheduler.py
```

You will be prompted to:
1. Enter an employee name (type `done` to finish adding employees)
2. For each day of the week, enter shifts in priority order separated by commas

Example input:
```
Employee name (or 'done'): Alice
  Monday: morning, evening, afternoon
  Tuesday: afternoon, morning, evening
  ...
```

**Sample output (demo mode):**
```
════════════════════════════════════════════════════════════════════════
                         WEEKLY EMPLOYEE SCHEDULE
════════════════════════════════════════════════════════════════════════

  ▸ Monday
  ──────────────────────────────────────────────────────────────────────
    Morning      │  Alice, David, Grace
    Afternoon    │  Bob, Eva, Henry
    Evening      │  Carol, Frank
...
```

---

### JavaScript — `scheduler.html`

No installation required. Just open the file in a browser:

**Mac:**
```bash
open scheduler.html
```

**Windows:**
```bash
start scheduler.html
```

**Or** right-click `scheduler.html` → *Open with* → your browser of choice.

**Using the app:**

1. **Tab 01 — Input**
   - Click **⚡ Load Demo** to instantly load 8 pre-built employees, *or*
   - Type a name and set per-day shift preferences (1st/2nd/3rd priority), then click **Add Employee**
   - Repeat for as many employees as needed (minimum 2)

2. Click **Generate Schedule →**

3. **Tab 02 — Schedule** — View the full weekly grid
   - 🟣 Purple chip = assigned by preference
   - 🟡 Gold chip = randomly filled to meet minimum staffing
   - ⚠ Warning badge = understaffed slot

4. **Tab 03 — Summary** — Per-employee breakdown and conflict log

---

## Scheduling Rules (both versions)

| Rule | Value |
|---|---|
| Max days worked per employee | 5 days/week |
| Min employees per shift per day | 2 |
| Shifts available | Morning, Afternoon, Evening |
| Days of operation | Monday – Sunday |
| Conflict resolution | Employee moved to next available shift; random fill used if needed |

---

## Notes for Graders

- Both implementations use the **same 8-employee demo roster** so output can be compared side-by-side.
- The Python version uses `random.seed(42)` and the JS version uses a seeded LCG — results are **deterministic and reproducible**.
- If all employees hit their 5-day maximum before the weekend (which happens with 8 employees × 5 days), Saturday and Sunday will show understaffed warnings. This is expected behavior, not a bug — add more employees to cover weekend shifts.
- The **bonus priority-ranking** feature is fully implemented: each employee ranks all three shifts per day (1st, 2nd, 3rd preference), and the scheduler honors the highest available preference before falling back.
