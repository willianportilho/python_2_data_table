from aff_pop import display_population_comparison


def run_test_cases():
    """Executes a suite of test scenarios for the population comparison tool.

    The suite includes:
    1. Base Case: Belgium vs France (from the project PDF).
    2. Extreme Scaling: China (Billions) vs Brunei (Thousands).
    3. Small Scale Comparison: Congo, Rep. vs Brunei.
    4. Error Handling: A non-existent country to test code resilience.

    Args:
        None
    Returns:
        None
    """

    print("--- Test 1: Base Case (Belgium vs France) ---")
    display_population_comparison("Belgium", "France")

    print("\n--- Test 2: Extreme Scaling (China vs Brunei) ---")
    display_population_comparison("China", "Brunei")

    print("\n--- Test 3: Small Scale (Congo, Rep. vs Brunei) ---")
    display_population_comparison("Congo, Rep.", "Brunei")

    print("\n--- Test 4: Small Scale (Cape Verde vs Brunei) ---")
    display_population_comparison("Cape Verde", "Brunei")

    print("\n--- Test 5: Small Scale (Palau vs Andorra) ---")
    display_population_comparison("Palau", "Andorra")

    print("\n--- Test 6: Normal Scale (Italy vs Japan) ---")
    display_population_comparison("Italy", "Japan")

    print("\n--- Test 7: Error Handling (Non-existent Country) ---")
    display_population_comparison("Hallownest", "France")

    print("\n--- Test 8: Error Handling (Non-existent Country) ---")
    display_population_comparison("Brazil", "Pharloom")


def main():
    """Main entry point for the tester script.

    Provides a clean execution environment and handles manual interrupts.

    Returns:
        None
    """
    try:
        print("Starting Population Comparison Tests...\n")
        run_test_cases()
        print("\nAll tests completed successfully.")
    except KeyboardInterrupt:
        print("\n\nTester interrupted by user. Exiting.")
    except Exception as e:
        print(f"\nAn unexpected error occurred during testing: {e}")


if __name__ == "__main__":
    main()
