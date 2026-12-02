import pandas as pd

# 1. Загрузка
df = pd.read_csv("data/students_dirty.csv")
print("До очистки:", df.shape)
print(df.head(5))
df.info()
# 2. Убираем лишние пробелы во всех текстовых ячейках
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

# 3. N/A и пустые строки -> NaN
df = df.replace(["N/A", ""], pd.NA)

# 4. Чистим символы: %, запятая -> точка
for col in ["study_hours", "attendance", "prev_score", "sleep_hours"]:
    df[col] = (df[col].astype(str)
               .str.replace("%", "", regex=False)
               .str.replace(",", ".", regex=False))
    df[col] = pd.to_numeric(df[col], errors="coerce")  # текст -> NaN

# 5. Удаляем полные дубликаты и полностью пустые строки
df = df.drop_duplicates()
df = df.dropna(how="all")

# 6. Отфильтровываем выбросы (физически невозможные значения)
df = df[
    (df["study_hours"].isna() | df["study_hours"].between(0, 16)) &
    (df["sleep_hours"].isna() | df["sleep_hours"].between(2, 12)) &
    (df["attendance"].isna() | df["attendance"].between(0, 100)) &
    (df["prev_score"].isna() | df["prev_score"].between(0, 100))
]

# 7. Заполняем пропуски медианой по числовым колонкам
num_cols = ["study_hours", "attendance", "prev_score", "sleep_hours"]
# Удаляем строки без целевой переменной, чтобы модель не училась на выдуманных ответах
df = df.dropna(subset=['prev_score'])
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# 8. student_id: приводим к int, отбрасываем строки без id
df["student_id"] = pd.to_numeric(df["student_id"], errors="coerce")
df = df.dropna(subset=["student_id"]).astype({"student_id": int})

print("После очистки:", df.shape)
print(df.describe())

# 9. Сохраняем чистый файл
df.to_csv("data/students_clean.csv", index=False)
print("Готово: students_clean.csv")