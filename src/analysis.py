import csv
from .utils import clean_missing_values


def load_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def average_salary(rows):
    salaries = []

    for r in rows:
        if r["salary"] != "":
            salaries.append(float(r["salary"]))

    return sum(salaries) / len(salaries) if salaries else 0


def department_counts(rows):
    counts = {}

    for r in rows:
        dept = r["department"]
        counts[dept] = counts.get(dept, 0) + 1

    return counts


def process_data(path):
    data = load_csv(path)
    data = clean_missing_values(data)

    return {
        "avg_salary": average_salary(data),
        "departments": department_counts(data)
    }
