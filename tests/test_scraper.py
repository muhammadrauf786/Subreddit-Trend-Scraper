import pytest
from src.trend_ai import TrendAnalyzer

def test_trend_analyzer_no_key():
    analyzer = TrendAnalyzer()
    analyzer.client.api_key = None
    trends = analyzer.analyze_trends(["test post"])
    assert len(trends) > 0
    assert "Trend" in trends[0]
