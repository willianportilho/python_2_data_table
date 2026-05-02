import pandas as pd


def load(path: str) -> pd.DataFrame:
    """
    Reads a CSV file, displays its dimensions, and returns it as a DataFrame.

    Args:
        path (str): The relative or absolute path to the .csv file.

    Returns:
        pd.DataFrame: A pandas DataFrame containing the loaded data if
        successful, None otherwise.
    """
    try:
        if not path.lower().endswith(".csv"):
            print("Error: The file format is not .csv")
            return None

        data = pd.read_csv(path)

        print(f"Loading dataset of dimensions {data.shape}")
        return data

    except FileNotFoundError:
        print(f"Error: The file '{path}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied for file '{path}'.")
    except pd.errors.EmptyDataError:
        print(f"Error: The file '{path}' is empty.")
    except pd.errors.ParserError:
        print(f"Error: The file '{path}' is not a valid csv.")
    except KeyboardInterrupt:
        print("Process interrupted by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    return None
