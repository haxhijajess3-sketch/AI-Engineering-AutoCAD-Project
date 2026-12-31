# AI-Assisted Engineering Design — Starter Project

A small Civil Engineering project demonstrating a practical workflow that can support
architectural planning and CAD work: calculating room areas from dimensions and
exporting a simple area schedule.

## What it does
- Reads room names, lengths, and widths from `rooms.csv`.
- Calculates each room's floor area in square metres.
- Exports the results to `area_schedule.csv`.
- Prints the total floor area.

## Requirements
- Python 3.8 or newer
- No external Python packages required

## How to run
1. Open a terminal in this project folder.
2. Run:

   ```bash
   python area_calculator.py
   ```

3. Open `area_schedule.csv` to view the calculated areas.

## Input format
Edit `rooms.csv` and add one room per line:

`room_name,length_m,width_m`

## Scope
This is a simple educational utility. It does not generate or modify AutoCAD
drawings, and its calculations should be checked before being used in a real
construction or engineering project.
