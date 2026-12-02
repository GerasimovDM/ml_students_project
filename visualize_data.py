import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('data/students_clean.csv')
print(df.head())
df.info()

plt.figure(figsize=(12, 5))
df_plot = df[df['study_hours']<15]
# График зависимости часов учебы от оценки
plt.subplot(1,2,1)
plt.scatter(df_plot.study_hours,
            df_plot.prev_score)
plt.xlabel('Часы учебы')
plt.ylabel('Оценка')

# График зависимости сна в часах от оценки
df_plot = df[df['sleep_hours']<15]
plt.subplot(1,2,2)
plt.scatter(df_plot.sleep_hours,
            df_plot.prev_score)
plt.xlabel('Сон в часах')
plt.ylabel('Оценка')

#plt.show()

import os
os.makedirs('images', exist_ok=True)
plt.savefig('images/plot_study_hours.png', bbox_inches='tight')