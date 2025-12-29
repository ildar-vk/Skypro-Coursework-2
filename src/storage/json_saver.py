# Исправьте импорты
from .base import FileWorker
from ..models.vacancy import Vacancy
import json
from typing import List, Dict, Any
from pathlib import Path


class JSONSaver(FileWorker):
    """Класс для сохранения вакансий в JSON-файл."""

    def __init__(self, filename: str = "vacancies.json"):
        """
        Инициализация JSON-хранилища.

        Args:
            filename: Имя файла для сохранения
        """
        self._filename = filename
        self._data_path = Path() / filename

    def _load_data(self) -> List[Dict[str, Any]]:
        """Загрузка данных из файла."""
        if not self._data_path.exists():
            return []

        try:
            with open(self._data_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                # Проверяем структуру данных (может быть список или словарь с ключом 'items')
                if isinstance(data, dict) and 'items' in data:
                    return data['items']
                elif isinstance(data, list):
                    return data
                else:
                    return []
        except (json.JSONDecodeError, IOError):
            return []

    def _save_data(self, data: List[Dict[str, Any]]) -> None:
        """Сохранение данных в файл в формате, соответствующем примеру из ТЗ."""
        try:
            # Сохраняем в том же формате, что и в примере из ТЗ
            save_data = {
                'items': data,
                'found': len(data),
                'pages': 1,
                'page': 0,
                'per_page': 100
            }

            with open(self._data_path, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
        except IOError as e:
            print(f"Ошибка при сохранении в файл: {e}")

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавление вакансии в JSON-файл (без дублирования)."""
        data = self._load_data()
        vacancy_dict = vacancy.to_dict()

        # Проверка на дубликаты по ID
        if not any(v.get('id') == vacancy.id for v in data):
            data.append(vacancy_dict)
            self._save_data(data)

    def add_vacancies(self, vacancies: List[Vacancy]) -> None:
        """Добавление нескольких вакансий в JSON-файл."""
        data = self._load_data()
        existing_ids = {v.get('id') for v in data}

        for vacancy in vacancies:
            if vacancy.id not in existing_ids:
                data.append(vacancy.to_dict())
                existing_ids.add(vacancy.id)

        self._save_data(data)

    def get_vacancies(self, criteria: Dict[str, Any] = None) -> List[Vacancy]:
        """
        Получение вакансий по критериям из JSON-файла.

        Args:
            criteria: Словарь с критериями фильтрации

        Returns:
            List[Vacancy]: Отфильтрованный список вакансий
        """
        if criteria is None:
            criteria = {}

        data = self._load_data()
        vacancies = [Vacancy(v) for v in data]

        # Фильтрация по ключевому слову
        if keyword := criteria.get('keyword'):
            keyword = keyword.lower()
            filtered = []
            for vacancy in vacancies:
                if (keyword in vacancy.name.lower() or
                        keyword in vacancy.requirement.lower() or
                        keyword in vacancy.responsibility.lower()):
                    filtered.append(vacancy)
            vacancies = filtered

        # Фильтрация по минимальной зарплате
        if min_salary := criteria.get('min_salary'):
            vacancies = [v for v in vacancies
                         if v.avg_salary and v.avg_salary >= min_salary]

        # Фильтрация по опыту работы
        if experience := criteria.get('experience'):
            vacancies = [v for v in vacancies
                         if experience.lower() in v.experience.lower()]

        # Сортировка по зарплате (по убыванию)
        if criteria.get('sort_by_salary', True):
            vacancies.sort(reverse=True)

        return vacancies

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаление вакансии из JSON-файла."""
        data = self._load_data()

        # Удаляем вакансии с таким же ID
        data = [v for v in data if v.get('id') != vacancy.id]

        self._save_data(data)

    def clear(self) -> None:
        """Очистка JSON-файла."""
        self._save_data([])