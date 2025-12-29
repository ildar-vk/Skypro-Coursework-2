# В начале файла
from __future__ import annotations
from typing import Optional, Dict, Any, List


class Vacancy:
    """Класс для представления вакансии."""

    __slots__ = ('_id', '_name', '_url', '_salary', '_employer',
                 '_requirement', '_responsibility', '_experience',
                 '_area', '_currency')

    def __init__(self, vacancy_data: Dict[str, Any]):
        """
        Инициализация вакансии на основе данных из API.

        Args:
            vacancy_data: Словарь с данными вакансии
        """
        self._id = vacancy_data.get('id', '')
        self._name = vacancy_data.get('name', '')
        self._url = vacancy_data.get('alternate_url', '')

        # Обработка зарплаты
        salary_info = vacancy_data.get('salary')
        if salary_info:
            self._salary = {
                'from': salary_info.get('from'),
                'to': salary_info.get('to'),
                'currency': salary_info.get('currency', 'RUR'),
                'gross': salary_info.get('gross', False)
            }
            self._currency = salary_info.get('currency', 'RUR')
        else:
            self._salary = {'from': None, 'to': None, 'currency': 'RUR', 'gross': False}
            self._currency = 'RUR'

        # Обработка работодателя
        employer_info = vacancy_data.get('employer', {})
        self._employer = employer_info.get('name', '')

        # Обработка требований и обязанностей
        snippet = vacancy_data.get('snippet', {})
        self._requirement = snippet.get('requirement', '')
        self._responsibility = snippet.get('responsibility', '')

        # Опыт работы
        experience_info = vacancy_data.get('experience', {})
        self._experience = experience_info.get('name', '')

        # Местоположение
        area_info = vacancy_data.get('area', {})
        self._area = area_info.get('name', '')

        # Валидация данных
        self._validate_data()

    def _validate_data(self) -> None:
        """Приватный метод валидации данных вакансии."""
        if not self._name:
            raise ValueError("Название вакансии обязательно")

        # Валидация зарплаты
        if self._salary['from'] is not None and self._salary['from'] < 0:
            self._salary['from'] = 0
        if self._salary['to'] is not None and self._salary['to'] < 0:
            self._salary['to'] = 0

        # Если указана только минимальная или максимальная зарплата
        if self._salary['from'] and self._salary['to'] and self._salary['from'] > self._salary['to']:
            self._salary['from'], self._salary['to'] = self._salary['to'], self._salary['from']

    @property
    def id(self) -> str:
        """ID вакансии."""
        return self._id

    @property
    def name(self) -> str:
        """Название вакансии."""
        return self._name

    @property
    def url(self) -> str:
        """URL вакансии."""
        return self._url

    @property
    def salary_from(self) -> Optional[int]:
        """Минимальная зарплата."""
        return self._salary['from']

    @property
    def salary_to(self) -> Optional[int]:
        """Максимальная зарплата."""
        return self._salary['to']

    @property
    def currency(self) -> str:
        """Валюта зарплаты."""
        return self._currency

    @property
    def avg_salary(self) -> Optional[int]:
        """
        Средняя зарплата.

        Returns:
            Optional[int]: Средняя зарплата или None, если зарплата не указана
        """
        if self._salary['from'] and self._salary['to']:
            return (self._salary['from'] + self._salary['to']) // 2
        elif self._salary['from']:
            return self._salary['from']
        elif self._salary['to']:
            return self._salary['to']
        return None

    @property
    def employer(self) -> str:
        """Название работодателя."""
        return self._employer

    @property
    def requirement(self) -> str:
        """Требования к кандидату."""
        return self._requirement

    @property
    def responsibility(self) -> str:
        """Обязанности."""
        return self._responsibility

    @property
    def experience(self) -> str:
        """Требуемый опыт работы."""
        return self._experience

    @property
    def area(self) -> str:
        """Местоположение."""
        return self._area

    @classmethod
    def cast_to_object_list(cls, vacancies_data: List[Dict[str, Any]]) -> List['Vacancy']:
        """
        Преобразование списка словарей в список объектов Vacancy.

        Args:
            vacancies_data: Список словарей с данными вакансий

        Returns:
            List[Vacancy]: Список объектов Vacancy
        """
        return [cls(vacancy) for vacancy in vacancies_data]

    def to_dict(self) -> Dict[str, Any]:
        """
        Преобразование объекта в словарь для сохранения в JSON.

        Returns:
            Dict[str, Any]: Словарь с данными вакансии
        """
        return {
            'id': self._id,
            'name': self._name,
            'url': self._url,
            'salary': self._salary,
            'employer': self._employer,
            'requirement': self._requirement,
            'responsibility': self._responsibility,
            'experience': self._experience,
            'area': self._area
        }

    def __str__(self) -> str:
        """Человекочитаемое представление вакансии."""
        salary_str = "Зарплата не указана"
        if self.avg_salary:
            if self._salary['from'] and self._salary['to']:
                salary_str = f"Зарплата: {self._salary['from']:,} - {self._salary['to']:,} {self._currency}"
            elif self._salary['from']:
                salary_str = f"Зарплата: от {self._salary['from']:,} {self._currency}"
            elif self._salary['to']:
                salary_str = f"Зарплата: до {self._salary['to']:,} {self._currency}"

        description = self._requirement or self._responsibility
        if description and len(description) > 100:
            description = description[:100] + "..."

        return (f"{'=' * 60}\n"
                f"Должность: {self._name}\n"
                f"Работодатель: {self._employer}\n"
                f"{salary_str}\n"
                f"Опыт: {self._experience}\n"
                f"Местоположение: {self._area}\n"
                f"Описание: {description}\n"
                f"Ссылка: {self._url}\n"
                f"{'=' * 60}")

    # Методы сравнения по зарплате
    def __lt__(self, other: 'Vacancy') -> bool:
        """Меньше (<) - сравнение по средней зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return (self.avg_salary or 0) < (other.avg_salary or 0)

    def __le__(self, other: 'Vacancy') -> bool:
        """Меньше или равно (<=) - сравнение по средней зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return (self.avg_salary or 0) <= (other.avg_salary or 0)

    def __gt__(self, other: 'Vacancy') -> bool:
        """Больше (>) - сравнение по средней зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return (self.avg_salary or 0) > (other.avg_salary or 0)

    def __ge__(self, other: 'Vacancy') -> bool:
        """Больше или равно (>=) - сравнение по средней зарплате."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return (self.avg_salary or 0) >= (other.avg_salary or 0)

    def __eq__(self, other: object) -> bool:
        """Равно (==) - сравнение по ID вакансии."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self._id == other._id

    def __hash__(self) -> int:
        """Хэш для использования в множествах."""
        return hash(self._id)