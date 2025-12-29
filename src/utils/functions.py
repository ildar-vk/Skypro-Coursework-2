# Исправьте импорты
from ..models.vacancy import Vacancy
from typing import List, Optional


def filter_vacancies(vacancies: List[Vacancy], filter_words: List[str]) -> List[Vacancy]:
    """
    Фильтрация вакансий по ключевым словам.

    Args:
        vacancies: Список вакансий
        filter_words: Список ключевых слов

    Returns:
        List[Vacancy]: Отфильтрованный список вакансий
    """
    if not filter_words:
        return vacancies

    filtered = []
    for vacancy in vacancies:
        vacancy_text = (vacancy.name + " " + vacancy.requirement + " " +
                        vacancy.responsibility).lower()

        # Проверяем, содержатся ли все ключевые слова в тексте вакансии
        if all(word.lower() in vacancy_text for word in filter_words if word):
            filtered.append(vacancy)

    return filtered


def get_vacancies_by_salary(vacancies: List[Vacancy], salary_range: str) -> List[Vacancy]:
    """
    Фильтрация вакансий по диапазону зарплат.

    Args:
        vacancies: Список вакансий
        salary_range: Диапазон зарплат в формате "100000-150000"

    Returns:
        List[Vacancy]: Отфильтрованный список вакансий
    """
    if not salary_range:
        return vacancies

    try:
        # Парсинг диапазона зарплат
        if '-' in salary_range:
            min_salary, max_salary = map(int, salary_range.split('-'))
        else:
            min_salary = int(salary_range)
            max_salary = float('inf')

        filtered = []
        for vacancy in vacancies:
            if vacancy.avg_salary and min_salary <= vacancy.avg_salary <= max_salary:
                filtered.append(vacancy)

        return filtered
    except ValueError:
        print("Некорректный формат диапазона зарплат!")
        return vacancies


def sort_vacancies(vacancies: List[Vacancy]) -> List[Vacancy]:
    """
    Сортировка вакансий по зарплате (по убыванию).

    Args:
        vacancies: Список вакансий

    Returns:
        List[Vacancy]: Отсортированный список вакансий
    """
    return sorted(vacancies, reverse=True)


def get_top_vacancies(vacancies: List[Vacancy], top_n: int) -> List[Vacancy]:
    """
    Получение топ N вакансий.

    Args:
        vacancies: Список вакансий
        top_n: Количество вакансий для вывода

    Returns:
        List[Vacancy]: Список из N лучших вакансий
    """
    if top_n <= 0:
        return vacancies
    return vacancies[:top_n]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    """
    Вывод вакансий в консоль.

    Args:
        vacancies: Список вакансий для вывода
    """
    if not vacancies:
        print("Вакансий не найдено.")
        return

    print(f"\nНайдено вакансий: {len(vacancies)}\n")
    for i, vacancy in enumerate(vacancies, 1):
        print(f"Вакансия #{i}")
        print(vacancy)
        print()