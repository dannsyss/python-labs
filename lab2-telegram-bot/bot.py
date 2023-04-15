"""Телеграм-бот-викторина: «Кто хочет стать миллионером» с вопросами по Python."""

import os

from aiogram import Bot, Dispatcher, executor, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from readfile import load_questions

TOKEN_API = os.getenv("BOT_TOKEN")
if not TOKEN_API:
    raise SystemExit("Не задана переменная окружения BOT_TOKEN")

bot = Bot(token=TOKEN_API)
dp = Dispatcher(bot)

questions = load_questions()

# Текущее состояние прохождения: номер вопроса и число верных ответов.
current = {"index": 0, "score": 0}


def build_keyboard(question: dict) -> InlineKeyboardMarkup:
    """Собирает клавиатуру с вариантами ответа для вопроса."""
    keyboard = InlineKeyboardMarkup(row_width=2)
    buttons = [
        InlineKeyboardButton(
            option["text"],
            callback_data=f"{index}:{int(option['correct'])}",
        )
        for index, option in enumerate(question["options"])
    ]
    keyboard.add(*buttons)
    return keyboard


@dp.message_handler(commands=["start"])
async def cmd_start(message: types.Message) -> None:
    """Сбрасывает прогресс и показывает первый вопрос."""
    current["index"] = 0
    current["score"] = 0
    question = questions[0]
    await message.answer(
        f"Вопрос 1 из {len(questions)}\n\n{question['question']}",
        reply_markup=build_keyboard(question),
    )


@dp.callback_query_handler()
async def handle_answer(callback: types.CallbackQuery) -> None:
    """Проверяет ответ и переходит к следующему вопросу или к итогу."""
    _, is_correct = callback.data.split(":")

    if is_correct == "1":
        current["score"] += 1
        await callback.answer("Правильно")
    else:
        await callback.answer("Не правильно")

    current["index"] += 1

    if current["index"] < len(questions):
        question = questions[current["index"]]
        await callback.message.edit_text(
            f"Вопрос {current['index'] + 1} из {len(questions)}\n\n"
            f"{question['question']}",
            reply_markup=build_keyboard(question),
        )
        return

    total = len(questions)
    score = current["score"]
    await callback.message.edit_text(
        f"<em>Пройдено вопросов</em>       — <b>{total}</b>\n"
        f"<em>Правильных ответов</em> — <b>{score}</b>"
    )


if __name__ == "__main__":
    executor.start_polling(dispatcher=dp, skip_updates=True)
