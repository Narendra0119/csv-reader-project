def search_data(data, column, value):
    """Search for rows where column == value"""
    return [row for row in data if row.get(column) == value]


def filter_by_column(data, column, condition):
    """Filter rows using any condition (lambda function)"""
    return [row for row in data if condition(row.get(column))]
