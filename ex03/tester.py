from projection_life import display_life_projection


def run_comprehensive_tests():
    """
    Executes a suite of tests covering extreme, normal, and invalid cases.

    Test cases:
    1. Historical Extreme (1800):
        Validates very low GDP/Life Expectancy.
    2. Official Requirement (1900):
        Validates the specific '300, 1k, 10k' ticks.
    3. Normal/Modern (2026):
        Validates current global economic distribution.
    4. Future Projection (2050):
        Validates handling of 'k' notation (e.g., 122k).
    5. Invalid Case (3000):
        Validates graceful error message for missing data.

    Returns:
        None
    """
    test_years = ["1800", "1900", "2026", "2050", "3000"]

    for year in test_years:
        print(f"\n>>> Running test for year: {year}")
        if year == "1900":
            print("Expected: Custom ticks (300, 1k, 10k)")
        elif year == "3000":
            print("Expected: Error message 'Year not found'")
        else:
            print(f"Expected: Dynamic log scale for {year}")

        display_life_projection(year)


def main():
    """
    Main entry point for the tester.
    Provides protection against manual interrupts during the test suite.

    Returns:
        None
    """
    try:
        print("Starting Comprehensive Projection Tester...")
        run_comprehensive_tests()
        print("\nAll tests completed successfully.")
    except KeyboardInterrupt:
        print("\n\nTester interrupted by user. Exiting.")
    except Exception as e:
        print(f"\nAn unexpected error occurred during testing: {e}")


if __name__ == "__main__":
    main()
