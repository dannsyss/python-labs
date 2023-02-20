# Лабораторные по Python — ОмГТУ, 2023

Четыре лабораторные работы по курсу «Основы профессиональной деятельности»
(ОмГТУ, группа ИВТ-223). Каждая лаба — отдельный самодостаточный каталог.

## Что внутри

| № | Каталог | Что делает | Стек |
|---|---|---|---|
| 1 | [`lab1-scraper`](lab1-scraper) | Собирает список кафедр ОмГТУ в текстовый файл | `requests`, `BeautifulSoup` |
| 2 | [`lab2-telegram-bot`](lab2-telegram-bot) | Telegram-бот «Кто хочет стать миллионером»: 8 вопросов по Python | `aiogram` |
| 3 | [`lab3-flask-wordcount`](lab3-flask-wordcount) | Загружает текстовый файл и находит самое частое слово | `Flask` |
| 4 | [`lab4-unit-tests`](lab4-unit-tests) | Юнит-тесты для приложения из лабы 3 | `unittest`, `Flask` |

## Требования

Python 3.10+.

```bash
pip install requests beautifulsoup4 lxml aiogram flask
```

Для лабы 2 нужен токен Telegram-бота (см. её README).

## Как запустить

```bash
# Лаба 1 — создаёт "Список кафедр.txt" рядом со скриптом
python lab1-scraper/Start.py

# Лаба 2 — сначала задать BOT_TOKEN
BOT_TOKEN=<token> python lab2-telegram-bot/bot.py

# Лаба 3 — http://127.0.0.1:5000
python lab3-flask-wordcount/main.py

# Лаба 4 — прогон тестов
cd lab4-unit-tests && python -m unittest
```

## Примечания

Лаба 4 переиспользует код приложения из лабы 3 и добавляет тесты, поэтому
`main.py` в двух каталогах намеренно почти совпадают.

Токен бота читается из переменной окружения `BOT_TOKEN` и в репозитории не
хранится.
