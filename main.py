#!/usr/bin/env python3
"""
Главный модуль курсовой работы №2: Поиск вакансий.
"""

from src.api.hh_api import HH
from src.models.vacancy import Vacancy
from src.storage.json_saver import JSONSaver
from src.utils import (  # Импортируем из пакета utils
    filter_vacancies,
    get_vacancies_by_salary,  # Правильное имя
    sort_vacancies,
    get_top_vacancies,
    print_vacancies
)


def user_interaction() -> None:
    """
    Функция для взаимодействия с пользователем через консоль.
    Соответствует примеру из ТЗ.
    """
    print("=" * 60)
    print("КУРСОВАЯ РАБОТА №2: ПОИСК ВАКАНСИЙ")
    print("=" * 60)

    # Создание экземпляра класса для работы с API
    hh_api = HH()

    # Ввод данных пользователем
    search_query = input("\nВведите поисковый запрос: ").strip()
    if not search_query:
        print("❌ Поисковый запрос не может быть пустым!")
        return

    try:
        top_n = int(input("Введите количество вакансий для вывода в топ N: "))
        if top_n <= 0:
            print("❌ Количество должно быть положительным числом!")
            return
    except ValueError:
        print("❌ Пожалуйста, введите корректное число!")
        return

    filter_words_input = input("Введите ключевые слова для фильтрации (через пробел): ").strip()
    filter_words = filter_words_input.split() if filter_words_input else []

    salary_range = input("Введите диапазон зарплат (например: 100000-150000): ").strip()

    print(f"\n🔍 Ищем вакансии по запросу: '{search_query}'...")

    try:
        # Получение вакансий с hh.ru
        hh_vacancies = hh_api.load_vacancies(search_query)

        if not hh_vacancies:
            print("😞 Вакансий не найдено.")
            return

        # Преобразование набора данных из JSON в список объектов
        vacancies_list = Vacancy.cast_to_object_list(hh_vacancies)
        print(f"✅ Найдено вакансий: {len(vacancies_list)}")

        # Инициализация хранилища
        json_saver = JSONSaver()

        # Сохранение информации о вакансиях в файл
        for vacancy in vacancies_list:
            json_saver.add_vacancy(vacancy)

        print(f"\n💾 Все вакансии сохранены в файл: {json_saver.filename}")

        # Фильтрация вакансий по ключевым словам
        if filter_words:
            filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
            print(f"\n🔍 После фильтрации по ключевым словам: {len(filtered_vacancies)} вакансий")
        else:
            filtered_vacancies = vacancies_list

        # Фильтрация по диапазону зарплат - используем правильное имя
        if salary_range:
            ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)  # Правильное имя!
            print(f"💰 После фильтрации по зарплате: {len(ranged_vacancies)} вакансий")
        else:
            ranged_vacancies = filtered_vacancies

        # Сортировка и получение топ N
        sorted_vacancies = sort_vacancies(ranged_vacancies)
        top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

        print(f"\n🏆 Топ-{len(top_vacancies)} вакансий:")
        print_vacancies(top_vacancies)

        # Дополнительные операции с файлом
        print("\n" + "=" * 60)
        print("📁 ДОПОЛНИТЕЛЬНЫЕ ОПЕРАЦИИ С ФАЙЛОМ:")

        # Пример удаления вакансии (из примера ТЗ)
        if vacancies_list:
            json_saver.delete_vacancy(vacancies_list[0])

        # Получение данных из файла
        saved_vacancies = json_saver.get_vacancies({})
        print(f"📄 В файле осталось вакансий: {len(saved_vacancies)}")

        print("\n✅ Работа программы завершена успешно!")

    except KeyboardInterrupt:
        print("\n\n👋 Программа прервана пользователем.")
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")


if __name__ == "__main__":
    user_interaction()