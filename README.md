# Terminal Snake (Python)

A compact terminal Snake game with wall and body collision, food placement, score tracking, and a persistent high score. It uses only the Python standard library.

## Requirements
- Python 3.9 or newer
- Windows terminal (the interactive controls use `msvcrt`)

## Run
```powershell
python snake.py
```
Use **W/A/S/D** to steer and **Q** to quit. The best score is stored in `highscore.json` beside the program.

## Tests
```powershell
python -m unittest -v
```
