from abc import ABC, abstractmethod


class BaseReport(ABC):
    """
    Базовый класс для репортов.
    """

    # Необходимые столбцы из CSV файла для этого конкретного отчета
    required_columns: set[str] = {}

    @abstractmethod
    def filter(self, rows: list[dict]):
        "Метод возвращает строки, принадлежащие этому конкретному отчету"

    @abstractmethod
    def sort(self, rows: list[dict]):
        "Метод возвращает строки, отсортированные в определенном порядке"

    @abstractmethod
    def columns(self):
        "Метод возвращает столбцы отчета для отображения в результирующей таблице"
