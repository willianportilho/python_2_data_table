from load_csv import load


def test_load():
    """Test cases for the load function in load_csv.py
    This function tests the load function with various scenarios, including:
    1. A valid CSV file to ensure it loads correctly.
    2. A non-existent file to check error handling for missing files.
    3. A file with an incorrect extension to verify the format check.
    Each test case prints the outcome, allowing for easy verification of the
    load function's behavior under different conditions.
    """

    # 1. Success Case: Valid file
    print("--- Test 1: Valid File ---")
    data = load("life_expectancy_years.csv")
    if data is not None:
        print("Success: Data loaded correctly.")
        # Printing only a slice to verify content
        print(data.iloc[:3, :5])

    print("\n--- Test 2: File Not Found ---")
    # 2. Error: Path does not exist
    load("non_existent_file.csv")

    print("\n--- Test 3: Wrong Extension ---")
    # 3. Error: Invalid extension (.txt instead of .csv)
    load("wrong_format.txt")


if __name__ == "__main__":
    test_load()
