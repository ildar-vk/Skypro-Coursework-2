# src/storage/__init__.py
"""
Модуль для работы с хранилищами данных.
"""

from .json_saver import JSONSaver
from .base import FileWorker

__all__ = ['JSONSaver', 'FileWorker']