# tests/test_project.py
import unittest
import json
import tempfile
import os
from src.api.hh import HH
from src.models.vacancy import Vacancy
from src.storage.json_saver import JSONSaver
from src.utils.functions import (
    filter_vacancies, get_vacancies_by_salary,
    sort_vacancies, get_top_vacancies
)


class TestVacancy(unittest.TestCase):
    """Тесты для класса Vacancy."""

    def setUp(self):
        """Настройка тестовых данных."""
        self.vacancy_data = {
            'id': '123456',
            'name': 'Python Developer',
            'alternate_url': 'https://hh.ru/vacancy/123456',
            'salary': {
                'from': 100000,
                'to': 150000,
                'currency': 'RUR',
                'gross': True
            },
            'employer': {'name': 'Test Company'},
            'snippet': {
                'requirement': 'Опыт работы с Python 3+ года',
                'responsibility': 'Разработка backend приложений'
            },
            'experience': {'name': 'От 3 до 6 лет'},
            'area': {'name': 'Москва'}
        }

    def test_vacancy_creation(self):
        """Тест создания вакансии."""
        vacancy = Vacancy(self.vacancy_data)

        self.assertEqual(vacancy.id, '123456')
        self.assertEqual(vacancy.name, 'Python Developer')
        self.assertEqual(vacancy.salary_from, 100000)
        self.assertEqual(vacancy.salary_to, 150000)
        self.assertEqual(vacancy.avg_salary, 125000)
        self.assertEqual(vacancy.employer, 'Test Company')

    def test_vacancy_comparison(self):
        """Тест сравнения вакансий."""
        vacancy1_data = self.vacancy_data.copy()
        vacancy1_data['salary']['from'] = 50000
        vacancy1_data['salary']['to'] = 80000

        vacancy2_data = self.vacancy_data.copy()
        vacancy2_data['id'] = '789012'
        vacancy2_data['salary']['from'] = 150000
        vacancy2_data['salary']['to'] = 200000

        vacancy1 = Vacancy(vacancy1_data)
        vacancy2 = Vacancy(vacancy2_data)

        self.assertTrue(vacancy1 < vacancy2)
        self.assertTrue(vacancy2 > vacancy1)
        self.assertFalse(vacancy1 == vacancy2)

    def test_vacancy_without_salary(self):
        """Тест вакансии без зарплаты."""
        data_without_salary = self.vacancy_data.copy()
        data_without_salary['salary'] = None

        vacancy = Vacancy(data_without_salary)

        self.assertIsNone(vacancy.salary_from)
        self.assertIsNone(vacancy.salary_to)
        self.assertIsNone(vacancy.avg_salary)


class TestJSONSaver(unittest.TestCase):
    """Тесты для класса JSONSaver."""

    def setUp(self):
        """Настройка тестовых данных."""
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_file.close()

        self.saver = JSONSaver(self.temp_file.name)

        self.vacancy_data = {
            'id': '123456',
            'name': 'Test Vacancy',
            'alternate_url': 'https://hh.ru/vacancy/123456',
            'salary': {'from': 100000, 'to': 150000, 'currency': 'RUR'},
            'employer': {'name': 'Test Company'},
            'snippet': {'requirement': 'Test', 'responsibility': 'Test'},
            'experience': {'name': 'Test'},
            'area': {'name': 'Test'}
        }

    def tearDown(self):
        """Очистка после тестов."""
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)

    def test_add_and_get_vacancies(self):
        """Тест добавления и получения вакансий."""
        vacancy = Vacancy(self.vacancy_data)

        # Добавляем вакансию
        self.saver.add_vacancy(vacancy)

        # Получаем вакансии
        vacancies = self.saver.get_vacancies()

        self.assertEqual(len(vacancies), 1)
        self.assertEqual(vacancies[0].id, '123456')

    def test_duplicate_vacancy(self):
        """Тест предотвращения дублирования вакансий."""
        vacancy = Vacancy(self.vacancy_data)

        # Добавляем вакансию дважды
        self.saver.add_vacancy(vacancy)
        self.saver.add_vacancy(vacancy)

        vacancies = self.saver.get_vacancies()

        # Должна быть только одна вакансия
        self.assertEqual(len(vacancies), 1)

    def test_delete_vacancy(self):
        """Тест удаления вакансии."""
        vacancy = Vacancy(self.vacancy_data)

        # Добавляем и удаляем вакансию
        self.saver.add_vacancy(vacancy)
        self.saver.delete_vacancy(vacancy)

        vacancies = self.saver.get_vacancies()

        self.assertEqual(len(vacancies), 0)

    def test_filter_vacancies(self):
        """Тест фильтрации вакансий."""
        vacancy = Vacancy(self.vacancy_data)
        self.saver.add_vacancy(vacancy)

        # Фильтрация по ключевому слову
        filtered = self.saver.get_vacancies({'keyword': 'Test'})
        self.assertEqual(len(filtered), 1)

        # Фильтрация по несуществующему ключевому слову
        filtered = self.saver.get_vacancies({'keyword': 'Nonexistent'})
        self.assertEqual(len(filtered), 0)


class TestUtilityFunctions(unittest.TestCase):
    """Тесты для вспомогательных функций."""

    def setUp(self):
        """Настройка тестовых данных."""
        self.vacancy1 = Vacancy({
            'id': '1',
            'name': 'Python Developer',
            'alternate_url': 'https://hh.ru/vacancy/1',
            'salary': {'from': 100000, 'to': 150000, 'currency': 'RUR'},
            'employer': {'name': 'Company A'},
            'snippet': {'requirement': 'Python experience', 'responsibility': 'Develop apps'},
            'experience': {'name': '3 years'},
            'area': {'name': 'Moscow'}
        })

        self.vacancy2 = Vacancy({
            'id': '2',
            'name': 'Java Developer',
            'alternate_url': 'https://hh.ru/vacancy/2',
            'salary': {'from': 80000, 'to': 120000, 'currency': 'RUR'},
            'employer': {'name': 'Company B'},
            'snippet': {'requirement': 'Java experience', 'responsibility': 'Backend development'},
            'experience': {'name': '2 years'},
            'area': {'name': 'SPb'}
        })

        self.vacancies = [self.vacancy1, self.vacancy2]

    def test_filter_vacancies_function(self):
        """Тест функции фильтрации вакансий."""
        # Фильтрация по ключевому слову
        filtered = filter_vacancies(self.vacancies, ['Python'])
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].id, '1')

        # Фильтрация по нескольким ключевым словам
        filtered = filter_vacancies(self.vacancies, ['Developer', 'experience'])
        self.assertEqual(len(filtered), 2)

    def test_sort_vacancies_function(self):
        """Тест функции сортировки вакансий."""
        sorted_vac = sort_vacancies(self.vacancies)

        # Python Developer должен быть первым (зарплата выше)
        self.assertEqual(sorted_vac[0].id, '1')
        self.assertEqual(sorted_vac[1].id, '2')

    def test_get_top_vacancies_function(self):
        """Тест функции получения топ N вакансий."""
        sorted_vac = sort_vacancies(self.vacancies)

        # Получаем топ 1 вакансию
        top_vac = get_top_vacancies(sorted_vac, 1)
        self.assertEqual(len(top_vac), 1)
        self.assertEqual(top_vac[0].id, '1')

        # Получаем топ 10 вакансий (больше чем есть)
        top_vac = get_top_vacancies(sorted_vac, 10)
        self.assertEqual(len(top_vac), 2)


if __name__ == '__main__':
    unittest.main()