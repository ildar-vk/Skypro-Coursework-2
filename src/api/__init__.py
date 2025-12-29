"""
Модуль для работы с API сервисов вакансий.
"""

from .base import Parser
from .hh_api import HH  # Используем HH вместо HeadHunterAPI

__all__ = ['Parser', 'HH']