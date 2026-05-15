def clean_missing_values(rows, fill_value=0):
    cleaned = []

    for row in rows:
        cleaned_row = {}
        for key, value in row.items():
            if value == "" or value is None:
                cleaned_row[key] = fill_value
            else:
                cleaned_row[key] = value
        cleaned.append(cleaned_row)

    return cleaned
