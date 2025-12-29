# src/api/base.py
from abc import ABC, abstractmethod
from typing import Dict, List, Any


class Parser(ABC):
    """Абстрактный класс для работы с API сервисов вакансий."""

    @abstractmethod
    def __init__(self, file_worker=None):
        """Инициализация парсера."""
        pass

    @abstractmethod
    def load_vacancies(self, keyword: str) -> None:
        """Загрузка вакансий по ключевому слову."""
        pass