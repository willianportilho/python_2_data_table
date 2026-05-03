import matplotlib.pyplot as plt
from load_csv import load


def display_country_life_expectancy(country_name: str):
    """
    Loads life expectancy data and plots a line graph for a specific country.

    Args:
        country_name (str): The name of the country to be plotted.

    Returns:
        None: Displays the plot window.
    """
    data = load("life_expectancy_years.csv")

    if data is None:
        return

    try:
        country_data = data[data['country'] == country_name]

        if country_data.empty:
            print(f"No data found for country: {country_name}")
            return

        years = country_data.columns[1:]
        life_expectancy = country_data.values[0][1:]

        plt.plot(years, life_expectancy)
        plt.title(f"{country_name} Life Expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life Expectancy")
        plt.xticks(years[::40])
        plt.show()

    except Exception as e:
        print(f"An error occurred while plotting the data: {e}")


def main():
    """
    Main function to execute the life expectancy plotting.
    This function calls the display_country_life_expectancy function
    for a specified country and handles any exceptions that may occur
    during execution.

    Returns:
    None: Executes the plotting function and handles exceptions.
    """
    try:
        display_country_life_expectancy("Brazil")
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Closing...")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
