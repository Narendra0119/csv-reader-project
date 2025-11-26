from reader import read_csv
from utils import search_data, filter_by_column

def main():
    print("=== CSV READER PROJECT ===")

    path = "data.csv"

    # Read CSV File
    data = read_csv(path)
    print("\n--- CSV Data Loaded Successfully ---")
    for row in data:
        print(row)

    # Search Example
    print("\n--- Search for Name: 'Ram' ---")
    result = search_data(data, "name", "Ram")
    print(result)

    # Filter Example
    print("\n--- Filter Age > 22 ---")
    filtered = filter_by_column(data, "age", lambda x: int(x) > 22)
    print(filtered)

if __name__ == "__main__":
    main()
