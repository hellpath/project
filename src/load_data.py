import csv

def load_cars(filepath):
    # Читает CSV с автомобилями и возвращает список словарей.
    rows = []

    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for raw_row in reader:
            # Пробуем аккуратно прочитать нужные поля; если пусто или ошибка — пропускаем строку
            try:
                year = int(raw_row["year"].strip())
                price = float(raw_row["selling_price"].strip())
                km = float(raw_row["km_driven"].strip())
            except (KeyError, ValueError, AttributeError):
                continue

            fuel = (raw_row.get("fuel") or "Unknown").strip()
            transmission = (raw_row.get("transmission") or "Unknown").strip()

            # Отсекаем явный мусор (например, год 0 или отрицательную цену)
            if year < 1965 or year > 2026 or price <= 0 or km < 0:
                continue

            rows.append({
                "year": year,
                "price": price,
                "km": km,
                "fuel": fuel,
                "transmission": transmission,
            })

    return rows