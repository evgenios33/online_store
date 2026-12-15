from abc import ABC, abstractmethod


class BaseCategory(ABC):
    """Общий абстрактный класс для классов 'Заказ' и 'Категория'."""

    name: str
    description: str

    def __init__(self, name, description):
        self.name = name
        self.description = description

    @abstractmethod
    def __str__(self) -> str:
        pass
