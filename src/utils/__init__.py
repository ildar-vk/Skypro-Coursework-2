"""
Вспомогательные функции для работы с вакансиями.
"""

from .functions import (
    filter_vacancies,
    get_vacancies_by_salary,
    sort_vacancies,
    get_top_vacancies,
    print_vacancies
)

__all__ = [
    'filter_vacancies',
    'get_vacancies_by_salary',
    'sort_vacancies',
    'get_top_vacancies',
    'print_vacancies'
]