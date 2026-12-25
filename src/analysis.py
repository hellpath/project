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


def run_numpy_block(rows):
    # Блок NumPy: одномерный массив цен, маска выше среднего и таблица (год, пробег)
    prices = np.array([r["price"] for r in rows], dtype=float)
    print("NumPy форма цен:", prices.shape)
    print(f"Средняя / максимальная цена: {prices.mean():.2f} {prices.max():.2f}")

    # Булева маска: оставляем только цены строго выше среднего
    above_avg = prices[prices > prices.mean()]
    print("Кол-во выше средней цены:", len(above_avg))

    # Таблица из двух числовых столбцов: год выпуска и пробег
    table = np.array([[r["year"], r["km"]] for r in rows], dtype=float)
    print("NumPy форма таблицы:", table.shape)
    print("Первые 3 строки, 2 столбца:\n", table[:3, :2])
    print("\n","="*20)

    return prices, table


def make_charts(project_root, by_year, by_fuel, prices, table):
    """Строит и сохраняет первые два графика в папку charts/."""
    charts_dir = os.path.join(project_root, "charts")
    os.makedirs(charts_dir, exist_ok=True)

    # 1. Линия: средняя цена по годам
    years = sorted(by_year.keys())
    year_prices = [by_year[y] for y in years]
    fig, ax = plt.subplots()
    ax.plot(years, year_prices, marker="o")
    ax.set_title("Средняя цена по году выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Средняя цена")
    fig.savefig(os.path.join(charts_dir, "price_by_year.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы: средняя цена по типу топлива (ось Y от 0)
    fuels = list(by_fuel.keys())
    fuel_prices = [by_fuel[f] for f in fuels]
    fig, ax = plt.subplots()
    ax.bar(fuels, fuel_prices)
    ax.set_ylim(bottom=0)
    ax.set_title("Средняя цена по типу топлива")
    ax.set_xlabel("Тип топлива")
    ax.set_ylabel("Средняя цена")
    fig.savefig(os.path.join(charts_dir, "price_by_fuel.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 3. Гистограмма: распределение цен
    fig, ax = plt.subplots()
    ax.hist(prices, bins=25)
    ax.set_title("Распределение цен автомобилей")
    ax.set_xlabel("Цена")
    ax.set_ylabel("Количество авто")
    fig.savefig(os.path.join(charts_dir, "price_hist.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 4. Точки (scatter): пробег против цены
    kms = table[:, 1]
    fig, ax = plt.subplots()
    ax.scatter(kms, prices, alpha=0.4)
    ax.set_title("Зависимость цены от пробега")
    ax.set_xlabel("Пробег, км")
    ax.set_ylabel("Цена")
    fig.savefig(os.path.join(charts_dir, "year_vs_price.png"), dpi=160, bbox_inches="tight")
    plt.close(fig)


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

    prices, table = run_numpy_block(rows)
    make_charts(project_root, by_year, by_fuel, prices, table)
    lines = [
        f"\nСтрок загружено: {len(rows)}",
        f"Сумма цен: {total_price(rows)}",
        f"Средняя цена: {average_price(rows):.2f}",
        f"Самая дорогая категория топлива: {top_fuel} ({top_fuel_price:.2f})",
        f"Средняя цена в {latest_year} году: {latest_year_price:.2f}",
        f"Механика vs Автомат: {manual_avg:.2f} vs {auto_avg:.2f}",
        f"Средняя цена на 1000 км пробега: {ratio_avg:.2f}",
    ]
    report_text = "\n".join(lines) + "\n"

    print(report_text)

    results_dir = os.path.join(project_root, "results")
    os.makedirs(results_dir, exist_ok=True)
    answers_path = os.path.join(results_dir, "answers.txt")
    with open(answers_path, mode="w", encoding="utf-8") as out:
        out.write(report_text)

if __name__ == "__main__":
    main()