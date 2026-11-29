import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# 1. Загрузка данных
df = pd.read_csv('data/students_clean.csv')

# 2. Создаем признаки (включая efficiency)
df['efficiency'] = df['study_hours'] / (df['sleep_hours'] + 1)
cols = ['study_hours', 'attendance', 'sleep_hours', 'efficiency']
X = df[cols]
y = df['prev_score']

# 3. Разделяем данные
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Настройка GridSearchCV
print("Начинаем поиск лучших параметров")
param_grid = {
    'n_estimators': [100, 300, 500],        # количество деревьев
    'max_depth': [10, 20, None],            # глубина деревьев
    'min_samples_split': [2, 5]             # минимальное число образцов для разделения
}

grid_search = GridSearchCV(
    estimator=RandomForestRegressor(random_state=42),
    param_grid=param_grid,
    cv=3,                                   # 3 фолда кросс-валидации
    scoring='neg_mean_absolute_error',
    n_jobs=-1,                              # использовать все ядра процессора
    verbose=2                               # выводить процесс поиска
)

# 5. Запускаем поиск
grid_search.fit(X_train, y_train)

# 6. Берем лучшую модель
best_model = grid_search.best_estimator_

# 7. Выводим лучшие параметры
print("\n=== ЛУЧШИЕ ПАРАМЕТРЫ ===")
print(grid_search.best_params_)
print(f"Лучшая MAE на кросс-валидации: {-grid_search.best_score_:.2f}")

# 8. Проверяем на тестовой выборке (на данных, которые модель не видела)
pred = best_model.predict(X_test)
test_mae = mean_absolute_error(y_test, pred)
print(f"MAE на тестовой выборке: {test_mae:.2f}")

# 9. Выводим важность признаков
print("\n=== ВАЖНОСТЬ ПРИЗНАКОВ ===")
for feature, importance in zip(cols, best_model.feature_importances_):
    print(f"{feature}: {importance:.2f}")

# 10. Проверка на новом студенте
new_student = pd.DataFrame([[6, 85, 7, 6 / (7 + 1)]], columns=cols)  # efficiency = 6 / 8 = 0.75
predicted = best_model.predict(new_student)[0]
print(f"\nПредсказанный балл для студента (6ч учебы, 85% посещаемости, 7ч сна): {predicted:.2f}")