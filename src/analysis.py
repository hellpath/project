import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_cars


def total_price(rows):
    # Сумма цен всех автомобилей.
    total = 0.0
    for row in rows:
        total += row["price"]
    return total


def average_price(rows):
    # Средняя цена автомобиля.
    if not rows:
        return 0.0
    return total_price(rows) / len(rows)


def group_average(rows, key):
    # Среднее значение цены по категории (например, fuel или year).
    sums = {}
    counts = {}

    for row in rows:
        group = row[key]
        sums[group] = sums.get(group, 0.0) + row["price"]
        counts[group] = counts.get(group, 0) + 1

    averages = {}
    for group in sums:
        averages[group] = sums[group] / counts[group]
    return averages


def best_category(averages):
    # Возвращает категорию с самым большим средним значением и само значение.
    best_name = None
    best_val = -1.0
    for name, val in averages.items():
        if val > best_val:
            best_val = val
            best_name = name
    return best_name, best_val


def compare_two_groups(rows, key, group_a, group_b):
    # Сравнивает среднюю цену двух групп (например, Manual и Automatic).
    vals_a = [r["price"] for r in rows if r[key] == group_a]
    vals_b = [r["price"] for r in rows if r[key] == group_b]

    avg_a = sum(vals_a) / len(vals_a) if vals_a else 0.0
    avg_b = sum(vals_b) / len(vals_b) if vals_b else 0.0
    return avg_a, avg_b


def price_per_1000_km(rows):
    # Новое вычисляемое число: цена на 1000 км пробега (если пробег > 0).
    ratios = []
    for row in rows:
        if row["km"] > 0:
            ratios.append(row["price"] / (row["km"] / 1000.0))
    return sum(ratios) / len(ratios) if ratios else 0.0




def main():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(project_root, "data", "Car details v3.csv")

    rows = load_cars(csv_path)
    if not rows:
        print("Нет данных для анализа.")
        return

    by_fuel = group_average(rows, "fuel")
    top_fuel, top_fuel_price = best_category(by_fuel)

    by_year = group_average(rows, "year")
    latest_year = max(by_year.keys())
    latest_year_price = by_year[latest_year]

    manual_avg, auto_avg = compare_two_groups(rows, "transmission", "Manual", "Automatic")
    ratio_avg = price_per_1000_km(rows)

    print("Строк загружено:", len(rows))
    print("Сумма цен:", total_price(rows))
    print(f"Средняя цена: {average_price(rows):.2f}")
    print(f"Самая дорогая категория топлива: {top_fuel} ({top_fuel_price:.2f})")
    print(f"Средняя цена в {latest_year} году: {latest_year_price:.2f}")
    print(f"Manual vs Automatic: {manual_avg:.2f} vs {auto_avg:.2f}")
    print(f"Средняя цена на 1000 км пробега: {ratio_avg:.2f}")

if __name__ == "__main__":
    main()