from scripts.script import generate_performance_report

def test_simple_average():
    rows = [
        {"position": "Backend Developer", "performance": "4.0"},
        {"position": "Backend Developer", "performance": "6.0"},
        {"position": "Frontend Developer", "performance": "4.5"},
    ]
    report = generate_performance_report(rows)

    # Backend average = 5.0
    assert any(r for r in report if r["position"] == "Backend Developer" and r["average_performance"] == 5.0)
    # Frontend average = 4.5
    assert any(r for r in report if r["position"] == "Frontend Developer" and r["average_performance"] == 4.5)
