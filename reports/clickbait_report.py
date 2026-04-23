from .base import BaseReport


CTR_THRESHOLD = 15.0 # кликабельность видео
RETENTION_THRESHOLD = 40.0 # процент удержания


class ClickbaitReport(BaseReport):
    required_columns = {"title", "ctr", "retention_rate"}

    def filter(self, rows: list[dict]) -> list[dict]:
        """Фильтрация записей по ctr и retention_rate"""
        return [
            row
            for row in rows
            if float(row["ctr"]) > CTR_THRESHOLD
            and float(row["retention_rate"]) < RETENTION_THRESHOLD
        ]

    def sort(self, rows: list[dict]) -> list[dict]:
        """Сортировка по полю ctr в убывающем порядке"""
        return sorted(rows, key=lambda x: float(x["ctr"]), reverse=True)

    def columns(self):
        """Необходимые названия столбцов"""
        return ["title", "ctr", "retention_rate"]
