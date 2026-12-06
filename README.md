# Week 1 Day 3: PyAutoGUI and Playwright Automation

Two small automation projects from Week 1 Day 3.

## Task 1: PyAutoGUI daily weather report bot (`daily_report_bot.py`)
A bot that does a morning report by controlling the mouse and keyboard, like a person would:
1. Opens Chrome (with Spotlight) and goes to AccuWeather for Coimbatore.
2. Copies the page text and finds the temperature.
3. Writes a short comment ("Very hot", "Warm", "Comfortable", "Cool").
4. Opens a Google Sheet and types a new row: **date and time | temperature | comment**.
5. Remembers the next row in `next_row.txt`, and saves a screenshot named with today's date, like `daily_report_2026-10-02.png`.

The date and time are made by the program at run time, not typed by hand.

Screenshot of a finished run: `assets/daily_report_2026-10-02.png`. Sample sheet: `assets/Daily_Weather_Report.xlsx`.

**Before running:** open `daily_report_bot.py` and put your own Google Sheet link in `SHEET_URL`.

**Mac note:** it uses the `command` key. On Windows change it to `ctrl`.

### Practice scripts
- `basic_pyautogui.py`: safety settings (`FAILSAFE`, `PAUSE`)
- `pyautogui_mouse.py`: move, click, right click and scroll
- `pyautogui_keyboard.py`: typing, copy and paste, holding shift

## Task 2: Playwright live cricket score (`cricbuzz_score.py`)
Opens Cricbuzz in a real browser, waits for the live score to appear (no fixed sleep), prints it and saves `score.png`.
`playwright_basic.py` is the warm-up: open Google, print the page title, save a screenshot.

Example result: `assets/score.png`.

## How to run
```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install              # downloads the browsers Playwright drives
python cricbuzz_score.py
python daily_report_bot.py      # click away from the terminal and don't touch the mouse!
```
Stop PyAutoGUI at any time by moving the mouse to a screen corner.

## What I learned
- PyAutoGUI controls the real mouse and keyboard, so waiting for apps to open matters.
- Playwright waits for the element you need, which is better than `sleep()`.
- Live scores load with JavaScript, so a simple download of the page would not see them.
