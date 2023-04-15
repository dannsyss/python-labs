"""Загружает вопросы викторины из JSON-файла рядом с модулем."""

import json
from pathlib import Path

QUESTIONS_PATH = Path(__file__).parent / "questions.json"


def load_questions() -> list[dict]:
    """Читает банк вопросов и возвращает список вопросов."""
    with open(QUESTIONS_PATH, encoding="utf-8") as file:
        return json.load(file)
