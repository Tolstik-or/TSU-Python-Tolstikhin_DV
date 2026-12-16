# -*- coding: utf-8 -*-
"""
Created on Sat Nov 14 20:43:28 2026

@author: Dik_or
"""


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("2025ds.csv")

months = {
    'января': '01', 'февраля': '02', 'марта': '03',
    'апреля': '04', 'мая': '05', 'июня': '06',
    'июля': '07', 'августа': '08', 'сентября': '09',
    'октября': '10', 'ноября': '11', 'декабря': '12'
}

def parse_date(value):
    day, rest = value.split(' ', 1)
    month, rest = rest.split(' ', 1)
    date_part, time_part = rest.split(', ')

    return pd.to_datetime(
        f"{date_part}-{months[month]}-{int(day):02d} {time_part}",
        format="%Y-%m-%d %H:%M"
    )

df['Date'] = df['Date'].apply(parse_date)




daily_articles = df.groupby(
    df['Date'].dt.date
).size()


plt.figure(figsize=(15, 6))

plt.plot(
    daily_articles.index,
    daily_articles.values,
    alpha=0.5,
    label='Публикации/Дни'
)

plt.title('Корреляция публикаций и времени')
plt.xlabel('дата')
plt.ylabel('кол-во статей')
plt.xticks(rotation=45)
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()










import matplotlib.pyplot as plt
import seaborn as sns

author_counts = df['Author'].value_counts().head(15)

plt.figure(figsize=(12, 7))

sns.barplot(
    x=author_counts.values,
    y=author_counts.index
)

plt.title('Наиболее частые авторы')
plt.xlabel('кол-во статей')
plt.ylabel('автор')

plt.tight_layout()
plt.show()
















import re
from collections import Counter
import matplotlib.pyplot as plt

stopwords = {
    'это', 'который', 'такой', 'свой', 'весь',
    'быть', 'мочь', 'стать', 'сказать', 'говорить',
    'год', 'день', 'человек', 'который', 'один',
    'этот', 'тот', 'также', 'еще', 'уже',
    'очень', 'пока', 'время', 'свой',
    'курск', 'курский', 'сообщать', 'курянин', 'сообщать', 'область', 'регион'
}

all_text = ' '.join(
    df['Lemmatized'].dropna().astype(str)
).lower()


words = re.findall(r'\b[а-яё]+\b', all_text)


words = [
    word for word in words
    if word not in stopwords and len(word) >= 4
]


word_counts = Counter(words).most_common(20)

word_df = pd.DataFrame(
    word_counts,
    columns=['Word', 'Frequency']
)

# плот
plt.figure(figsize=(12, 7))

plt.barh(
    word_df['Word'][::-1],
    word_df['Frequency'][::-1]
)

plt.title('Наичастейшие леммы')
plt.xlabel('кол-во')
plt.ylabel('лемма')

plt.tight_layout()
plt.show()














import seaborn as sns
import matplotlib.pyplot as plt

top_authors = df['Author'].value_counts().head(15).index

author_category = df[
    df['Author'].isin(top_authors)
].pivot_table(
    index='Author',
    columns='Category',
    values='Title',
    aggfunc='count',
    fill_value=0
)

plt.figure(figsize=(10, 8))

sns.heatmap(
    author_category,
    annot=True,
    fmt='d',
    cmap='Blues'
)

plt.title('автор-категория')
plt.xlabel('категория')
plt.ylabel('автор')

plt.tight_layout()
plt.show()

