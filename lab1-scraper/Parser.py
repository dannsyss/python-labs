# Учебная работа по парсингу сайтов

from bs4 import BeautifulSoup  # импортируем библиотеку BeautifulSoup
import requests  # импортируем библиотеку requests


def parse():
    lt = []
    url = (
        'https://www.omgtu.ru/general_information/the-structure/'
        'the-department-of-university.php'
    )
    # отправляем GET-запрос и получаем ответ
    page = requests.get(url)
    print(page.status_code)  # смотрим ответ
    soup = BeautifulSoup(page.text, 'html.parser')  # передаем страницу в bs4

    tags = soup.find('div', id='pagecontent')

    for tag in tags.findAll('a'):
        lt.append(tag.text.strip())

    file = open('Список кафедр.txt', 'w')
    for department in lt:
        print(department)
        file.write(department)
        file.write("\n")
    file.close()

    print('Файл "Список кафедр.txt" создан')
