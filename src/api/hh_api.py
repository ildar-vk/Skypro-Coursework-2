# src/api/hh.py
import requests
from .base import Parser
from typing import Dict, List, Any

# Исправьте импорты в начале файла
from .base import Parser  # Правильный относительный импорт
import requests
from typing import Dict, List, Any

class HH(Parser):
    """
    Класс для работы с API HeadHunter.
    Наследуется от абстрактного класса Parser.
    """

    def __init__(self, file_worker=None):
        """
        Инициализация API hh.ru.

        Args:
            file_worker: Объект для работы с файлами (необязательно)
        """
        self.url = 'https://api.hh.ru/vacancies'
        self.headers = {'User-Agent': 'HH-User-Agent'}
        self.params = {'text': '', 'page': 0, 'per_page': 100}
        self.vacancies = []
        super().__init__(file_worker)

    def _connect(self) -> bool:
        """
        Приватный метод для проверки подключения к API.

        Returns:
            bool: True если подключение успешно
        """
        try:
            response = requests.get(self.url, headers=self.headers,
                                    params={'per_page': 1})
            return response.status_code == 200
        except requests.RequestException:
            return False

    def load_vacancies(self, keyword: str) -> List[Dict[str, Any]]:
        """
        Загрузка вакансий по ключевому слову.

        Args:
            keyword: Поисковый запрос

        Returns:
            List[Dict]: Список словарей с вакансиями
        """
        if not self._connect():
            raise ConnectionError("Не удалось подключиться к API hh.ru")

        self.params['text'] = keyword
        self.params['page'] = 0
        self.vacancies = []

        # Загружаем до 20 страниц (как в примере из ТЗ)
        while self.params.get('page') != 20:
            try:
                response = requests.get(self.url, headers=self.headers,
                                        params=self.params)
                response.raise_for_status()

                data = response.json()
                vacancies = data.get('items', [])
                self.vacancies.extend(vacancies)

                self.params['page'] += 1

                # Проверяем, есть ли еще страницы
                if self.params['page'] >= data.get('pages', 1):
                    break

            except requests.RequestException as e:
                print(f"Ошибка при загрузке страницы {self.params['page']}: {e}")
                break

        return self.vacancies

    def get_vacancies(self, keyword: str, **kwargs) -> List[Dict[str, Any]]:
        """
        Получение вакансий с дополнительными параметрами.

        Args:
            keyword: Поисковый запрос
            **kwargs: Дополнительные параметры

        Returns:
            List[Dict]: Список вакансий
        """
        # Обновляем параметры запроса
        if kwargs:
            self.params.update(kwargs)

        return self.load_vacancies(keyword)