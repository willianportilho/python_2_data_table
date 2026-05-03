import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
from load_csv import load


def parse_population(value):
    """Parses a population value from a string or number.
    Supports formats like '1.5M', '2B', '500K', or
    numeric values.

    Args:
        value (str or int or float): The population value to parse.
    Returns:
        float: The population as a float.
    Errors:
        If the value cannot be parsed, returns 0.0.
    """
    if isinstance(value, (int, float)):
        return float(value)

    value = value.strip().upper()

    if value.endswith('K'):
        return float(value[:-1]) * 1e3
    elif value.endswith('M'):
        return float(value[:-1]) * 1e6
    elif value.endswith('B'):
        return float(value[:-1]) * 1e9

    try:
        return float(value)
    except ValueError:
        return 0.0


def format_scale(x, _):
    """Formats a population value for display on the y-axis.
    Converts large numbers into a more readable format with
    appropriate suffixes (K for thousands, M for millions, B for billions).

    Args:
        x (float): The population value to format.
        _: Unused parameter required by FuncFormatter.

    Returns:
        str: The formatted population value as a string.
    """
    if x >= 1e9:
        val = x / 1e9
        return f'{val:g}B'
    elif x >= 1e6:
        val = x / 1e6
        return f'{val:g}M'
    elif x >= 1e3:
        val = x / 1e3
        return f'{val:g}k'
    else:
        return f'{x:g}'


def display_population_comparison(country1: str, country2: str):
    """Displays a population comparison between two countries.
    This function loads population data from a CSV file,
    extracts the relevant data for the specified countries,
    and plots the population trends over time.

    Args:
        country1 (str): The name of the first country to compare.
        country2 (str): The name of the second country to compare.
    Returns:
        None
    Errors:
        If the CSV file cannot be loaded, it will print an error
            message and return.
        If either country is not found in the data, it will print an error
            message and return.
        If any other error occurs during plotting,
            it will catch the exception and print an error message.
    """
    data = load('population_total.csv')

    if data is None:
        return

    try:
        c1_data = data[data['country'] == country1]
        c2_data = data[data['country'] == country2]

        if c1_data.empty:
            print(f"Error: Country not found: {country1}")
            return
        elif c2_data.empty:
            print(f"Error: Country not found: {country2}")
            return

        years = [col for col in data.columns[1:] if 1800 <= int(col) <= 2050]

        y1 = [parse_population(value) for value in c1_data[years].values[0]]
        y2 = [parse_population(value) for value in c2_data[years].values[0]]

        plt.plot(years, y1, label=country1)
        plt.plot(years, y2, label=country2, color='green')
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.xticks(years[::40])
        plt.gca().yaxis.set_major_locator(MaxNLocator(nbins=4))
        plt.gca().yaxis.set_major_formatter(FuncFormatter(format_scale))
        plt.legend(loc='lower right')

        plt.show()

    except Exception as e:
        print(f"An error occurred while plotting: {e}")


def main():
    """Main function to execute the population comparison.
    This function calls the display_population_comparison function
    with predefined countries and handles keyboard interrupts gracefully.

    Errors:
        If the user interrupts the program (e.g., by pressing Ctrl+C),
        it will catch the KeyboardInterrupt and print a message before exiting.

    Returns:
        None
    """
    try:
        display_population_comparison("Brazil", "France")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Exiting gracefully.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
