import csv

filename = "nba_players.csv"

def mean(numbers):
    if len(numbers) == 0:
        return 0.0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

def median(numbers):
    n = len(numbers)
    if n == 0:
        return 0.0

    # sorting list to find median
    sorted_num = sorted(numbers)
    middle = n // 2 

    # checking if it's odd or even
    if n % 2 == 1:
        return sorted_num[middle]
    else:
        return (sorted_num[middle - 1] + sorted_num[middle]) / 2

def mode(numbers):
    if len(numbers) == 0:
        return 0.0

    counts = {} # mapping the number to its # of occurences 
    for num in numbers:
        if num not in counts:
            counts[num] = 0
        counts[num] += 1

    max_count = 0
    mode_value = None
    for num in counts:
        if counts[num] > max_count:
            max_count = counts[num]
            mode_value = num

    return mode_value


# helper function to check if dataset value is a number 
def is_float(value):
    try:
        float(value)
        return True
    except ValueError:
        return False

def main():
    f = open(filename, newline="", encoding="utf-8")
    reader = csv.DictReader(f)
    rows = []
    for row in reader:
        rows.append(row)

    fieldnames = reader.fieldnames
    f.close()

    # checking if file is empty 
    if rows is None or len(rows) == 0 or fieldnames is None:
        return

    print("CSV file:", filename)
    print()

    # finding numeric columns 
    column_is_numeric = {}
    for col in fieldnames:
        column_is_numeric[col] = True

    # go through every value and check if isn't a number 
    for row in rows:
        for col in fieldnames:
            value = row[col].strip() # extracting value 
            if value == "": # empty = skip 
                continue
            if not is_float(value):
                column_is_numeric[col] = False

    
    numeric_columns = {}      # mapping column name to list of numbers
    non_numeric_columns = {}  # column name to strings

    # filling in fields 
    for col in fieldnames:
        if column_is_numeric[col]:
            numeric_columns[col] = []
        else:
            non_numeric_columns[col] = set()

    # filling in both numeric/non-numeric values
    for row in rows:
        for col in fieldnames:
            value = row[col].strip()
            if value == "":
                continue

            if column_is_numeric[col]:
                # storing number values after conversion
                num_value = float(value)
                numeric_columns[col].append(num_value)
            else:
                # storing string values
                non_numeric_columns[col].add(value)


    print("Numeric columns" )
    print()
    
    for col in numeric_columns:
        values = numeric_columns[col]
        if len(values) == 0:
            print(col, " no data")
            continue

        col_mean = mean(values)
        col_median = median(values)
        col_mode = mode(values)

        print("Numeric Column:", col)
        print("  Mean: ", round(col_mean, 2))
        print("  Median:", round(col_median, 2))
        print("  Mode:  ", round(col_mode, 2))
        print()

    print("Non-numeric columns" )
    print()

    for col in non_numeric_columns:
        unique_values = non_numeric_columns[col]
        print("Column:", col)
        print("  Unique values:", len(unique_values))
        print()

if __name__ == "__main__":
    main()






