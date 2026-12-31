import csv
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_DIR / "rooms.csv"
OUTPUT_FILE = PROJECT_DIR / "area_schedule.csv"


def main():
    total_area = 0.0
    results = []

    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            name = row["room_name"].strip()
            length = float(row["length_m"])
            width = float(row["width_m"])

            if length <= 0 or width <= 0:
                raise ValueError(f"Dimensions for {name!r} must be greater than zero.")

            area = length * width
            total_area += area
            results.append({
                "room_name": name,
                "length_m": f"{length:.2f}",
                "width_m": f"{width:.2f}",
                "area_m2": f"{area:.2f}",
            })

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        fieldnames = ["room_name", "length_m", "width_m", "area_m2"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Calculated {len(results)} rooms.")
    print(f"Total floor area: {total_area:.2f} m²")
    print(f"Saved area schedule to: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
