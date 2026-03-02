# Gamer Break Reminder

Simple script that tracks running game processes and reminds you to take breaks.

Quick start (from project folder):

1. Create and activate venv:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
2. Install runtime deps:
```powershell
python -m pip install -r requirements.txt
```
3. Install locally (optional) to get `gamer-break` command:
```powershell
python -m pip install .
# then run
gamer-break
```
4. Or build a Windows EXE with PyInstaller:
```powershell
python -m pip install pyinstaller
python -m PyInstaller --onefile --console Main.Py
```

Notes:
- The tracker uses process names from `psutil` and the interactive `game_maker()` to set tracked games.
- For quick testing, temporarily shorten the 45 minute timer in `Functions.py`.

alternative start:
# Gamer Break Reminder

## Installation

1. Install Python (3.10+)

2. Clone the repository
git clone https://github.com/CalvinW777/Gamer_Break_Reminder.git

3. Enter the folder
cd Gamer_Break_Reminder

4. Install dependencies
pip install -r requirements.txt

5. Run the program
python Main.py
