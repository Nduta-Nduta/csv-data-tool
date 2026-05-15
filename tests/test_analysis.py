from src.analysis import average_salary, department_counts


def test_average_salary():
    data = [
        {"salary": "100"},
        {"salary": "200"}
    ]
    assert average_salary(data) == 150.0


def test_department_counts():
    data = [
        {"department": "A"},
        {"department": "A"},
        {"department": "B"}
    ]
    assert department_counts(data) == {"A": 2, "B": 1}
