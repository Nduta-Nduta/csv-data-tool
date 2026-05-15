from src.analysis import process_data


def main():
    result = process_data("data/sample.csv")

    print("\n=== DATA ANALYSIS REPORT ===")
    print(f"Average Salary: {result['avg_salary']}")

    print("\nDepartment Counts:")
    for dept, count in result["departments"].items():
        print(f"- {dept}: {count}")


if __name__ == "__main__":
    main()
