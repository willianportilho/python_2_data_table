import matplotlib.pyplot as plt
from load_csv import load


def parse_value(value):
    """
    Converts data values to float, handling 'k' notation for thousands.
    Example: '11.1k' becomes 11100.0. Uppercase 'K' is also supported.

    Args:
        value: The raw value from the CSV (string or numeric).

    Returns:
        float: The numeric representation of the value.
    """
    if isinstance(value, str):
        if value.lower().endswith('k'):
            return float(value[:-1]) * 1000
    try:
        return float(value)
    except (ValueError, TypeError):
        return 0.0


def format_k(x, _):
    """
    Formats numbers into a 'k' suffix format for values >= 1000.
    Example: 1000 -> 1k, 100000 -> 100k, 300 -> 300.

    Args:
        x (float): The numeric value to format.
        _: Unused tick position parameter.

    Returns:
        str: The formatted string.
    """
    if x >= 1000:
        return f'{x/1000:g}k'
    return f'{x:g}'


def display_life_projection(year: str = "1900"):
    """
    Loads GDP and Life Expectancy datasets and displays a scatter plot.

    The function extracts the specified year column from both datasets
    and plots them using a logarithmic scale on the X-axis.

    Args:
        year (str): The year for which to display projection data.
        Default is "1900".

    Returns:
        None

    Errors:
        Prints an error message if the files cannot be loaded, if the year
        is missing, or if an exception occurs during plotting.
    """
    gdp_dt = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    life_expectancy_dt = load("life_expectancy_years.csv")

    if gdp_dt is None or life_expectancy_dt is None:
        return

    try:
        if year not in gdp_dt.columns \
                or year not in life_expectancy_dt.columns:
            print(f"Error: Year '{year}' not found in the datasets.")
            return

        gdp_1900 = gdp_dt[year].apply(parse_value)
        life_1900 = life_expectancy_dt[year]

        plt.scatter(gdp_1900, life_1900)
        plt.title(year)
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.xscale("log")

        if year == "1900":
            plt.xticks([300, 1000, 10000], labels=["300", "1k", "10k"])
        else:
            plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(format_k))

        plt.show()

    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    """
    Main function to execute the life expectancy projection script.

    Handles the execution logic and ensures a clean exit if the user
    interrupts the program.

    Returns:
        None
    """
    try:
        display_life_projection("1900")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Exiting gracefully.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
