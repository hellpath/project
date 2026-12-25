import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_cars


def total_price(rows):
    """Сумма цен всех автомобилей."""
    total = 0.0
    for row in rows:
        total += row["price"]
    return total


def average_price(rows):
    """Средняя цена автомобиля."""
    if not rows:
        return 0.0
    return total_price(rows) / len(rows)


def main():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(project_root, "data", "Car details v3.csv")

    rows = load_cars(csv_path)
    print("Строк загружено:", len(rows))
    print("Сумма цен:", total_price(rows))
    print(f"Средняя цена: {average_price(rows):.2f}")


if __name__ == "__main__":
    main()