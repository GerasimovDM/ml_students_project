import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

df = pd.read_csv('data/students_clean.csv')

cols = ['study_hours', 'attendance', 'sleep_hours']
X = df[cols]
y = df['prev_score']
#Разделяем данные на обучающую и тестовую выборки в пропорции 80/20
#Заполняем данные медианой(устойчива к выбросам)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
medians = X_train.median()
X_train = X_train.fillna(medians)

#Инициализируем модель "Случайный лес" (Random Forest).
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Делаем предсказания для тестовой выборки
pred = model.predict(X_test)
mean_absolute_error(y_test, pred)
print("\nВажность признаков:")
for feature, importance in zip(cols, model.feature_importances_):
    print(f"{feature}: {importance:.2f}")

print()
print("Средняя ошибка модели:", mean_absolute_error(y_test, pred))

print()
new_student = pd.DataFrame([[6, 85, 7]], columns=cols)
print("Предсказанный балл:", model.predict(new_student)[0])