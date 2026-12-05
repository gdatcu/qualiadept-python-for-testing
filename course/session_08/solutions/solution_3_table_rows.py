def rows_to_dicts(headers, rows):
    records = []
    for row in rows:
        if len(row) != len(headers):
            raise ValueError(f"the row has {len(row)} cells, the header has {len(headers)}")
        values = [cell.strip() or None for cell in row]
        records.append(dict(zip(headers, values)))
    return records


def find_row(records, criteria):
    for record in records:
        if all(record.get(key) == value for key, value in criteria.items()):
            return record
    return None
