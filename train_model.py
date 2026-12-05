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
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
medians = X_train.median()
X_train = X_train.fillna(medians)
X_test = X_test.fillna(medians)

from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression

# 1. Базовая модель (предсказывает среднее значение)
dummy = DummyRegressor()
dummy.fit(X_train, y_train)
dummy_pred = dummy.predict(X_test)
print(f"MAE Dummy (среднее): {mean_absolute_error(y_test, dummy_pred):.2f}")

# 2. Линейная регрессия
lr = LinearRegression()
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
print(f"MAE Linear Regression: {mean_absolute_error(y_test, lr_pred):.2f}")

# 3. Random Forest (с фиксированным random_state!)
model = RandomForestRegressor(n_estimators=300, max_depth=15, random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print(f"MAE Random Forest: {mean_absolute_error(y_test, pred):.2f}")