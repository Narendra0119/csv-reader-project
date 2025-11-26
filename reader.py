import csv

def read_csv(path):
    data = []
    try:
        with open(path, "r") as file:
            csv_reader = csv.DictReader(file)
            for row in csv_reader:
                data.append(row)
        return data
    except FileNotFoundError:
        print("❌ CSV file not found!")
        return []
