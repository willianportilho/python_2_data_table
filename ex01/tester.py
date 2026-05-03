from aff_life import display_country_life_expectancy


def run_tests():
    """
    Executes a series of tests for the display_country_life_expectancy
    function, covering valid countries, non-existent countries,
    and invalid input types.

    Each test case is described and executed,
    with results printed to the console.

    Returns:
    None: Executes the tests and prints results to the console.
    """
    test_cases = [
        ("France", "Valid Country (France)"),
        ("Brazil", "Valid Country (Brazil)"),
        ("Atlantis", "Non-existent Country (Atlantis)"),
        (123, "Invalid Input Type (Integer 123)"),
        (None, "Invalid Input Type (None)")
    ]

    for country, description in test_cases:
        print(f"\n--- Test: {description} ---")
        try:
            display_country_life_expectancy(country)
        except Exception as e:
            print(f"Test failed with unexpected error: {e}")


def main():
    """
    Entry point for the tester script.
    This function initiates the testing process for the
    display_country_life_expectancy function,
    handling any keyboard interruptions gracefully.

    Returns:
    None: Starts the testing process and handles interruptions.
    """
    print("Starting Life Expectancy Plotting Tests...\n")
    try:
        run_tests()
        print("\nAll tests completed.")
    except KeyboardInterrupt:
        print("\nTesting interrupted by user.")


if __name__ == "__main__":
    main()
