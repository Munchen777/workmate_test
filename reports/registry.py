from .base import BaseReport
from .clickbait_report import ClickbaitReport


# Чтобы добавить новый тип отчета
# 1. Создаем новый модуль в ./reports/ , наследуясь от BaseReport
# 2. Добавляем в REGISTRY["название репорта"] = созданный подкласс от BaseReport
REGISTRY: dict[str, BaseReport] = {
    "clickbait": ClickbaitReport,
}


def get_report(report_name: str) -> BaseReport:
    if report_name not in REGISTRY:
        available = ", ".join(REGISTRY)
        raise ValueError(f"Unavailable report type: {report_name}\nAvailable: {available}")
    return REGISTRY[report_name]()
