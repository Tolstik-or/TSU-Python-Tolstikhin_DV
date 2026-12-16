# -*- coding: utf-8 -*-
"""
Created on Wed Oct 21 13:26:14 2026

@author: Dik_or
"""

import numpy as np
import pandas as pd
import re
import nltk
# nltk.download('stopwords')
# import string

##Чтение датасета с текстом
df = pd.read_csv("reviews.csv", encoding='UTF8', sep="\t")
# df.head(10)

##Нижний регистр. Например, Товар --> товар, УРА --> ура
df['text_lower']  = df['review'].str.lower()
df['text_lower'].head()

#Удаление пунктуации
df['text_lower'] = df['text_lower'].str.replace('[^\w\s]','')
df['text_lower'].head()

#Удаление стоп-слов
#Импорт стоп-слов из бибилиотеки nltk
from nltk.corpus import stopwords
STOPWORDS = set(stopwords.words('russian'))
# функция, удаляющая стопслова из текстов

def stopwords(text):
    return " ".join([word for word in str(text).split() if word not in STOPWORDS])
# Применим функцию удаления стоп-слов
df["text_lower"] = df["text_lower"].apply(stopwords)
df["text_lower"].head()

#Удаление высокочастотных слов
from collections import Counter
cnt = Counter()
for text in df["text_lower"].values:
    for word in text.split():
        cnt[word] += 1
        
cnt.most_common(20)


#ужаление часто встречающиеся слов в корпусе при помощи tf-idf
# Удаление самых частотных слов
freq = set([w for (w, wc) in cnt.most_common(10)])
# функция удаления слов
def freqwords(text):
    return " ".join([word for word in str(text).split() if word not 
in freq])
# применение функции
df["text_lower"] = df["text_lower"].apply(freqwords)
df["text_lower"].head()


#Удаление низкочастотных слов
freq = pd.Series(' '.join(df['text_lower']).split()).value_counts()[-10:] # 10 rare words
freq = list(freq.index)
df['text_lower'] = df['text_lower'].apply(lambda x: " ".join(x for x in x.split() if x not in freq))
df['text_lower'].head()

# Удаление эмодзи
def emoji(string):
    emoji_pattern = re.compile("["
                           u"\U0001F600-\U0001F64F"  # emoticons
                           u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                           u"\U0001F680-\U0001F6FF"  # transport & map symbols
                           u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
                           u"\U00002702-\U000027B0"
                           u"\U000024C2-\U0001F251"
                           "]+", flags=re.UNICODE)
    return emoji_pattern.sub(r'', string)
#passing the emoji function to 'text_rare'
df['text_lower'] = df['text_lower'].apply(emoji)

#Удаление цифр
df['text_lower'] = df['text_lower'].str.replace('\d+', '') 
df['text_lower'].head()

#Удаление URL
# Function for url's
def remove_urls(text):
    url_pattern = re.compile(r'https?://\S+|www\.\S+')
    return url_pattern.sub(r'', text)
# Examples
text = "This is my website, https://www.link.com"

#Passing the function to 'text_rare'
df['text_lower'] = df['text_lower'].apply(remove_urls)

#Удаление HTML-тегов
from bs4 import BeautifulSoup
#Function for removing html

def html(text):
    return BeautifulSoup(text, "html.parser").text
# Examples
text = """<div>
<h1> Это </h1>
<p> странца</p>
<a href="https://www.link.com/"> пример</a>
</div>
"""
print(html(text))
# Passing the function to 'text_rare'
df['text_lower'] = df['text_lower'].apply(html)

#Токенизация
def tokenization(text):
    text = re.split('\W+', text)
    return text
# Passing the function to 'text_rare' and store into'text_token'
df['ready'] = df['text_lower'].apply(lambda x: tokenization(x.lower()))
df[['ready']].head()    

#Можно выполнить при помощи NLTK. Заодно проведем лемматизацию
from pymorphy3 import MorphAnalyzer
from nltk import sent_tokenize, word_tokenize, regexp_tokenize

def tokenize_lemmas(sent, pat=r"(?u)\b\w\w+\b", morph=MorphAnalyzer()):
    return [morph.parse(tok)[0].normal_form 
            for tok in regexp_tokenize(sent, pat)]
df["text_lower"] = df["text_lower"].map(lambda x: " ".join(tokenize_lemmas(x)))
df[['text_lower']].head()


#Исходя из цели автоматической обработки текста, выберем необходимые варианты предобработки текста. 
#Например, для классификации можно воспользоваться нижним регистром, удалением  пунктуации, ссылок, стоп-слов, 
#произвести лемматизацию и токенизацию
##ИЛИ воспользоваться только удалением ссылок. Т.к. это актуальнее для НС, а выбор предобработки сделал для Машинного обученя
df['text_ready']  = df['review'].str.lower()
df['text_ready'] = df['text_ready'].str.replace('\d+', '') 
df['text_ready'] = df['text_ready'].str.replace('[^\w\s]','')
df["text_ready"] = df["text_ready"].apply(stopwords)
df['text_ready'] = df['text_ready'].apply(emoji)
df['text_ready'] = df['text_ready'].apply(remove_urls)
df['text_ready'] = df['text_ready'].apply(html)
df["text_ready"] = df["text_ready"].map(lambda x: " ".join(tokenize_lemmas(x)))
df[['text_ready']].head()



df.to_csv("reviews_processed.csv", index=False, encoding="utf-8-sig")
