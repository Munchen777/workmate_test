import pytest

from reports import (
    BaseReport,
    ClickbaitReport,
    get_report,
)


@pytest.fixture
def sample_data():
    return [
        {"title": "Clickbait video", "ctr": "20.0", "retention_rate": "25"},
        {"title": "High CTR, high retention", "ctr": "18.0", "retention_rate": "65"},
        {"title": "Low CTR, low retention", "ctr": "10.0", "retention_rate": "20"},
        {"title": "On the boundary CTR", "ctr": "15.0", "retention_rate": "30"},
        {"title": "On the boundary retention", "ctr": "20.0", "retention_rate": "40"},
        {"title": "Another clickbait", "ctr": "25.0", "retention_rate": "10"},
    ]


@pytest.fixture
def report():
    return ClickbaitReport()


class TestClickbaitInstance:
    def test_includes_high_ctr_low_retention(self, report, sample_data):
        result = report.filter(sample_data)
        titles = {row["title"] for row in result}
        assert "Clickbait video" in titles
        assert "Another clickbait" in titles
    
    def test_excludes_high_retention(self, report, sample_data):
        result = report.filter(sample_data)
        titles = {row["title"] for row in result}
        assert "High CTR, high retention" not in titles
    
    def test_excludes_low_ctr(self, report, sample_data):
        result = report.filter(sample_data)
        titles = {row["title"] for row in result}
        assert "Low CTR, low retention" not in titles
    
    def test_boundary_ctr_is_excluded(self, report, sample_data):
        result = report.filter(sample_data)
        titles = {row["title"] for row in result}
        assert "On the boundary CTR" not in titles
    
    def test_low_retention_rate(self, report, sample_data):
        result = report.filter(sample_data)
        titles = {row["title"] for row in result}
        assert "On the boundary retention" not in titles

    def test_empty_input(self, report: ClickbaitReport):
        assert report.filter([]) == []


def test_contains_required_columns(report: ClickbaitReport):
    columns: list[str] = report.columns()
    assert "title" in columns
    assert "ctr" in columns
    assert "retention_rate" in columns


class TestRegistry:
    def test_get_report_returns_clickbait_instance(self):
        g: BaseReport = get_report("clickbait")
        assert isinstance(g, ClickbaitReport)
