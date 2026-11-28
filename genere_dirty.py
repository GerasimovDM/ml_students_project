import csv
import random

random.seed(42)

def make_dirty_value(value, chance=0.15):
    """Случайно портит значение разными способами."""
    r = random.random()
    if r < chance * 0.25:
        return ""                                   # пропуск
    elif r < chance * 0.40:
        return "N/A"                                # пропуск текстом
    elif r < chance * 0.55:
        return "  " + str(value) + "  "             # лишние пробелы
    elif r < chance * 0.70:
        return str(value) + "%"                     # лишний символ (для посещаемости)
    elif r < chance * 0.85:
        return str(value).replace(".", ",")         # запятая вместо точки
    else:
        return value

rows = []
for i in range(1, 201):
    study_hours = round(random.uniform(0, 10), 1)
    attendance = round(random.uniform(50, 100), 1)
    sleep_hours = round(random.uniform(4, 10), 1)
    base = 30 + study_hours * 4 + attendance * 0.4 + sleep_hours * 1.5
    prev_score = round(min(100, max(0, base + random.gauss(0, 5))), 1)

    # иногда добавляем выбросы
    if random.random() < 0.05:
        study_hours = round(random.uniform(20, 40), 1)   # невозможные часы учебы
    if random.random() < 0.05:
        sleep_hours = round(random.uniform(15, 24), 1)   # невозможный сон
    if random.random() < 0.05:
        prev_score = round(random.uniform(150, 200), 1)  # балл > 100

    row = [
        i if random.random() > 0.05 else "",             # иногда нет ID
        make_dirty_value(study_hours),
        make_dirty_value(attendance),
        make_dirty_value(prev_score),
        make_dirty_value(sleep_hours),
    ]
    rows.append(row)

# дубликаты строк (10% от данных)
for _ in range(20):
    rows.append(random.choice(rows).copy())

# полностью пустая строка
rows.append(["", "", "", "", ""])

# строка с текстом вместо чисел
rows.append([201, "много", "высокая", "хороший", "норм"])

random.shuffle(rows)

with open("data/students_dirty.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["student_id", "study_hours", "attendance", "prev_score", "sleep_hours"])
    writer.writerows(rows)

print(f"Файл students_dirty.csv создан: {len(rows)} строк (включая мусор)")