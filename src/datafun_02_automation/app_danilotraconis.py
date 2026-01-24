"""app_danilotraconis.py - Project script.

Author: Danilo Traconis
Date: 2026-01

Practice key Python skills:
- docstring comments used at the start of each module and function
- pathlib for cross-platform file paths
- creating and writing files
- type hints (explicit types)
- logging (preferred over print)
- repetition patterns:
  - for year in range(...)
  - for item in list
  - list comprehension
  - while loop
- standard Python entry point pattern (if __name__ == "__main__":)

OBS:
  This is your file to practice and customize.
  Find the TODO comments, and as you complete each task, remove the TODO note.
  : Make all your files start with your name or alias in the filename

: Change the Author line of the docstring above to your name or alias.

: RENAME this file from app_yourname.py to something
      that includes your name or alias, e.g., app_stellar_analytics.py.

: Update the opening line of the docstring above to match the new file name.

: Update the associated `uv run python` command in the README.md file.
"""


# === DECLARE IMPORTS (BRING IN FREE CODE) ===

import logging
from pathlib import Path
import time
from typing import Final

# External (must be listed in pyproject.toml)
from datafun_toolkit.logger import get_logger, log_header

# === CONFIGURE LOGGER ONCE PER MODULE (FILE) ===

LOG: logging.Logger = get_logger("P02", level="DEBUG")

# === DECLARE SOME GLOBAL VARIABLES ===

# Find the current working directory (cwd) using pathlib.
# Use UPPER_SNAKE_CASE for constant names.
# Use `type hints` with Final for constants.

ROOT_DIR: Final[Path] = Path.cwd()

REGIONS: Final[list[str]] = [
    "North America",
    "South America",
    "Europe",
    "Asia",
    "Africa",
    "Oceania",
    "Middle East",
]

# === HERE IS A HELPER FUNCTION THAT WRITES A FILE AND LOGS IT ===


def write_text_file(path: Path, content: str) -> None:
    """Write content to a text file (overwriting if it exists).

    Arguments:
        path: Full path to the file to create/write.
        content: Text content to write.

    Returns:
        None
    """
    path.write_text(content, encoding="utf-8")
    LOG.info(f"WROTE file: {path.name}")


# === DECLARE REPETITION FUNCTION 1: FOR EACH IN NUMERIC RANGE ===


def create_files_from_numeric_range() -> None:
    # : Create a file for each year in the range 2023 to 2026 inclusive.
    # : Change the docstring, variable names, code, and log messages accordingly.
    # : Change the filename format to start with your name or alias.
    # : Customize the content of each created file.
    """Create one file per year for a given inclusive year range.

    Arguments: None

    Returns:  None
    """
    # Log the start of this function
    LOG.info("START FUNCTION 1: create_files_from_numeric_range()")

    # Define a variable for the start
    start_year: int = 2023
    # Define a variable for the end
    end_year: int = 2026

    # LOG the starting name and value
    LOG.info(f"Starting year: {start_year}")

    # LOG the ending name and value
    LOG.info(f"Ending year: {end_year}")

    # For each number in the range (add one to the end to be INCLUSIVE)
    for year_number in range(start_year, end_year + 1):
        # Define a filename that starts with my name and uses the year number
        filename: str = f"danilotraconis_year_{year_number}.txt"
        # Define the path for my new file
        path: Path = ROOT_DIR / filename
        # Define some content to put in the new file
        content: str = f"Here is my report for year number: {year_number}\n"
        # Call the provided helper function to write the file and log it
        write_text_file(path, content)


# === DECLARE REPETITION FUNCTION 2: FOR ITEM IN LIST ===


def create_files_from_list() -> None:
    # : Create a file for each item in a list (do not use pets).
    # : Change the docstring, variable names, code, and log messages accordingly.
    # : Change the filename format to start with your name or alias.
    # : Customize the content of each created file.
    """Create files based on a list of math names.

    Arguments: None
    Returns:  None
    """
    # Log the start of this function
    LOG.info("START FUNCTION 2: create_files_from_list()")

    # Define a math list
    math_list: list[str] = ["Algebra", "Calculus", "Complex Analysis", "Geometry"]

    # Log my math list
    LOG.info(f"math list ={math_list}")

    # For each math name in the math list (must have a colon and indentation matters!)
    for math in math_list:
        # Define a filename that starts with my name and uses this math name
        filename: str = f"danilotraconis_{math}.txt"
        # Define the path for my new file
        path: Path = ROOT_DIR / filename
        # Define some content to put in the new file
        content: str = f"Here is my data for the math topics: '{math}'\n"
        # Call the provided helper function to write the file and log it
        write_text_file(path, content)


# === DECLARE REPETITION FUNCTION 3: USING LIST COMPREHENSION ===


def create_files_using_list_comprehension() -> None:
    # TODO: Create a file for each item in a new list you transformed USING A LIST COMPREHENSION (do not use pets).
    # TODO: Change the docstring, variable names, code, and log messages accordingly.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.
    """Create files by transforming names using list comprehension.

    Arguments: None

    Returns: None
    """
    # Log the start of this function
    LOG.info("START FUNCTION 3: create_files_using_list_comprehension()")
    LOG.info("WHY: Use list comprehension to TRANSFORM a list into a new list.")
    LOG.info("WHY: They are super compact list transformations.")
    LOG.info("Read it as <do this logic> FOR each <item> IN <list>.")

    # Define my holidays list
    holiday_list: list[str] = ["halloween", "christmas", "easter", "thanksgiving"]
    # Log my holiday list
    LOG.info(f"holiday list ={holiday_list}")

    # Define a prefix (or any other transformation logic)
    prefix = "favorite"

    # Use list comprehension syntax to create a new list from the holiday list
    favorite_holidays: list[str] = [f"{prefix}_{name}" for name in holiday_list]

    # For each favorite name in the new favorite list
    for holiday in favorite_holidays:
        # Define a file name that starts with my name and uses this favorite name
        filename: str = f"danilotraconis_{holiday}.txt"
        # Define the path for my new file
        path: Path = ROOT_DIR / filename
        # Define some content to put in the new file
        content: str = f"Here is the special data about my '{holiday}'\n"
        # Call the provided helper function to write the file and log it
        write_text_file(path, content)


# === DECLARE REPETITION FUNCTION 4: WHILE LOOP (PERIODIC) ===


def create_files_periodically() -> None:
    # TODO: Create at least 5 files and less than 25 files with a delay between each creation.
    # TODO: Change the filename format to start with your name or alias.
    # TODO: Customize the content of each created file.
    """Create a small number of files with a delay between each creation.

    Arguments: None
    Returns:   None
    """
    # Log the start of this function
    LOG.info("START FUNCTION 4: create_files_periodically()")
    LOG.info("WHY: Use while loop for REPETITIVE tasks with a WAIT or DELAY.")

    # Define wait_seconds: Seconds to wait between file writes.
    wait_seconds: int = 1
    # Define count: How many files to create.
    count: int = 7

    # Log the wait_seconds
    LOG.info(f"Waiting seconds between files: {wait_seconds}")
    # Log the count
    LOG.info(f"Number of files to create: {count}")

    # Define a counter variable
    i: int = 1

    # While the counter is less than or equal to the count
    while i <= count:
        # Define a filename that starts with my name and uses the counter
        # Use 02d formatting for leading zeros and two digits
        filename: str = f"danilotraconis_{i:02d}.txt"
        # Define the path for my new file
        path: Path = ROOT_DIR / filename
        # Define some content to put in the new file
        content: str = f"One small mistake here... and this process won't ever stop:  {i}\n"
        # Call the provided helper function to write the file and log it
        write_text_file(path, content)

        # Log the wait time
        LOG.info(f"Waiting {wait_seconds} seconds...")

        # Call the time.sleep() function to wait for the given number of wait_seconds
        time.sleep(wait_seconds)
        # IMPORTANT: Remember to increment the counter variable to avoid an infinite loop!
        # Set the value of i to itself plus one (this is the same as i = i + 1)
        i += 1


# === DEFINE THE MAIN FUNCTION ===


def main() -> None:
    """Entry point for the script.

    Creates files as visible artifacts which will be committed to Git.

    Arguments: None
    Returns:   None
    """
    log_header(LOG, "Automation: Creating Files with Repetition Patterns")

    LOG.info("START main()")

    # Task 1. Create one file for each number in a range
    create_files_from_numeric_range()

    # Task 2. Create one file for each item in a list
    create_files_from_list()

    # Task 3. Use a list comprehension to make a list from a list - then create a file for each
    create_files_using_list_comprehension()

    # Task 4. Create files periodically
    create_files_periodically()

    # To Delete these text files while working, run this command in terminal:
    # rm *.txt

    LOG.info("END main()")


# === CONDITIONAL EXECUTION GUARD ===

if __name__ == "__main__":
    main()
