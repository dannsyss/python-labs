from flask import Flask, render_template, request
import os

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def find_word():
    if request.method == "POST":
        file = request.files['file']
        if file:
            # сохраняем загруженный файл в папку upload
            filename = file.filename
            upload_dir = os.path.join(app.root_path, 'upload')
            os.makedirs(upload_dir, exist_ok=True)
            file_path = os.path.join(upload_dir, filename)
            file.save(file_path)

            # читаем текст и разбиваем его на слова
            with open(file_path, 'r') as f:
                data = f.read().replace('\n', ' ')
            words = data.split(' ')

            # считаем, сколько раз встречается каждое слово
            word_count = {}
            for word in words:
                if word in word_count:
                    word_count[word] += 1
                else:
                    word_count[word] = 1
            # выбираем слово с наибольшим числом вхождений
            max_word = max(word_count, key=word_count.get)

            result = (max_word, word_count[max_word])
            print(result)
            return render_template('index.html', result=result)
    return render_template('index.html')


if __name__ == '__main__':
    app.run()
