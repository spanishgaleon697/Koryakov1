import numpy as np
import pandas as pd
import plotly.express as px

COMMON_TEMPLATE = 'plotly_white'
COLOR_MAP = {'female': '#E05A47', 'male': '#2B5C8F'}

# url = 'https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv'
url = 'titanic.csv'
df = pd.read_csv(url)

print('--- 1. ПЕРВЫЕ 5 СТРОК ТАБЛИЦЫ ---')
print(df.head())

print('\n--- 2. ИНФОРМАЦИЯ О ДАТАСЕТЕ И ТИПАХ ДАННЫХ ---')
print(df.info())

print('\n--- 3. ОПИСАТЕЛЬНАЯ СТАТИСТИКА ---')
print(df.describe())

print('\n--- 4. КОЛИЧЕСТВО ПРОПУСКОВ ДО ОБРАБОТКИ ---')
print(df.isnull().sum())

num_cols = df.select_dtypes(include=[np.number]).columns
cat_cols = df.select_dtypes(exclude=[np.number]).columns

for col in num_cols:
    median_val = df[col].median()
    df[col] = df[col].fillna(median_val)

for col in cat_cols:
    mode_val = df[col].mode()[0]
    df[col] = df[col].fillna(mode_val)

print('\n--- 5. КОЛИЧЕСТВО ПРОПУСКОВ ПОСЛЕ ОБРАБОТКИ ---')
print(df.isnull().sum())

duplicates_count = df.duplicated().sum()
print('\n--- 6. ПРОВЕРКА ДУБЛИКАТОВ ---')
print(f'Найдено полных дубликатов строк: {duplicates_count}')

df = df.drop_duplicates().reset_index(drop=True)

df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
df['FarePerPerson'] = (df['Fare'] / df['FamilySize']).round(2)

print('\n--- 7. ПРОВЕРКА НОВЫХ СТОЛБЦОВ ---')
print(df[['Name', 'SibSp', 'Parch', 'FamilySize', 'Fare', 'FarePerPerson']].head())

num_cols_updated = df.select_dtypes(include=[np.number]).columns
corr_matrix = df[num_cols_updated].corr()

print('\n--- 8. МАТРИЦА КОРРЕЛЯЦИИ ---')
print(corr_matrix.round(2))

fig_corr = px.imshow(
    corr_matrix,
    text_auto='.2f',
    color_continuous_scale='RdBu_r',
    template=COMMON_TEMPLATE,
    title='Матрица корреляции числовых признаков',
    labels={'color': 'Корреляция'},
)
fig_corr.show()

grouped_stats = (
    df.groupby('Sex')['Fare']
    .agg(
        Количество_записей='count',
        Среднее_значение='mean',
        Медиана='median',
    )
    .round(2)
    .reset_index()
)

print('\n--- 9. СТАТИСТИКА ПО КАТЕГОРИЯМ (ПОЛ -> СТОИМОСТЬ БИЛЕТА) ---')
print(grouped_stats)

pivot = pd.pivot_table(
    df,
    values='Survived',
    index='Pclass',
    columns='Sex',
    aggfunc='mean',
).round(3)

print('\n--- 10. СВОДНАЯ ТАБЛИЦА (ДОЛЯ ВЫЖИВШИХ ПО КЛАССУ КАЮТЫ И ПОЛУ) ---')
print(pivot)

filtered_df = df[(df['Pclass'] == 1) & (df['Survived'] == 1)]

top_5_best = filtered_df.sort_values(by='Fare', ascending=False).head(5)
print('\n--- 11. ТОП-5 ЛУЧШИХ (САМЫЕ ДОРОГИЕ БИЛЕТЫ СРЕДИ ВЫЖИВШИХ 1-ГО КЛАССА) ---')
print(top_5_best[['Name', 'Sex', 'Age', 'Fare', 'FamilySize']])

top_5_worst = filtered_df.sort_values(by='Fare', ascending=True).head(5)
print('\n--- 12. ТОП-5 ХУДШИХ (САМЫЕ ДЕШЕВЫЕ БИЛЕТЫ СРЕДИ ВЫЖИВШИХ 1-ГО КЛАССА) ---')
print(top_5_worst[['Name', 'Sex', 'Age', 'Fare', 'FamilySize']])

pivot_long = pivot.reset_index().melt(
    id_vars='Pclass',
    var_name='Sex',
    value_name='SurvivalRate',
)

fig_bar = px.bar(
    pivot_long,
    x='Pclass',
    y='SurvivalRate',
    color='Sex',
    barmode='group',
    text_auto='.1%',
    color_discrete_map=COLOR_MAP,
    template=COMMON_TEMPLATE,
    title='1. Доля выживших пассажиров по классу каюты и полу',
    labels={
        'Pclass': 'Класс каюты (1 — высший, 3 — низший)',
        'SurvivalRate': 'Доля выживших',
        'Sex': 'Пол пассажира',
    },
)
fig_bar.update_traces(textposition='outside')
fig_bar.update_layout(yaxis_tickformat='.0%', yaxis_range=[0, 1.1])
fig_bar.update_xaxes(dtick=1)
fig_bar.show()

fig_box = px.box(
    df,
    x='Pclass',
    y='Fare',
    color='Sex',
    color_discrete_map=COLOR_MAP,
    template=COMMON_TEMPLATE,
    title='2. Распределение стоимости билетов (Fare) по классам кают и полу',
    labels={
        'Pclass': 'Класс каюты',
        'Fare': 'Стоимость билета (фунты стерлингов)',
        'Sex': 'Пол пассажира',
    },
)
fig_box.update_xaxes(dtick=1)
fig_box.show()

fig_scatter = px.scatter(
    df,
    x='FamilySize',
    y='Fare',
    color='Pclass',
    trendline='ols',
    template=COMMON_TEMPLATE,
    title='3. Зависимость стоимости билета от размера семьи (с линией тренда)',
    labels={
        'FamilySize': 'Размер семьи на борту (чел.)',
        'Fare': 'Стоимость билета (фунты стерлингов)',
        'Pclass': 'Класс каюты',
    },
)
fig_scatter.show()

fig_heatmap = px.imshow(
    pivot,
    text_auto='.1%',
    color_continuous_scale='Blues',
    aspect='auto',
    template=COMMON_TEMPLATE,
    title='4. Тепловая карта сводной таблицы: доля выживших (Класс × Пол)',
    labels={
        'x': 'Пол пассажира',
        'y': 'Класс каюты',
        'color': 'Доля выживших',
    },
)
fig_heatmap.update_yaxes(dtick=1)
fig_heatmap.show()
