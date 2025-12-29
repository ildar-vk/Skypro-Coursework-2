# src/storage/base.py
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from ..models.vacancy import Vacancy


class FileWorker(ABC):
    """Абстрактный класс для работы с файлами."""

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавление вакансии в файл."""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Dict[str, Any]) -> List[Vacancy]:
        """Получение вакансий по критериям."""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаление вакансии из файла."""
        pass

    @abstractmethod
    def clear(self) -> None:
        """Очистка файла."""
        pass