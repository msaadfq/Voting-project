# Voting-project
Muhammad Saad Farooq-T0449946

What my code does:
the code creates a Voting Analysis System that helps users work with election data. The program lets users find constituencies by region, see how many MPs belong to each party, check how many votes each party got, and look up candidates. It also checks the user's age before they can use the program and saves their information (name, age, voting stats) in CSV files.



Key Issues:
User Experience: Making sure the system is easy to use and provides clear results for users.
Data Management: Safely storing and accurately retrieving large amounts of election data beacuse it has hundreds or rows.

How I Solved These Issues:
Easy-to-Use Design: The program now has simple input questions and clear results, making it easy for people to use and understand.
Accurate Calculations and Data Display: By using Pandas, my program does accurate math on data and shows statistics correctly.

Pseudocode:

Start

Load Data
  Open CSV files and load data into dictionaries:
    - Open "name_age.csv" to store user information (name and age).
    - Open "EditedData.csv" to read election-related data.

Welcome Age
  Ask for the user's name and date of birth.
  Validate the user's age (18+) to ensure they can proceed with the program.
  If valid, save user data into "name_age.csv".

Menu
  Show the main menu with options to:
    1: Search Constituency by Region
    2: Find Number of MPs for a Party
    3: View Party Vote Statistics
    4: Search Candidates by Name
    5: Exit Program

Region-Based Constituency Search
  Ask the user to select a region from a predefined list (e.g., "East Midlands").
  Display constituencies and results based on user input.
  Display counts for constituency types (e.g., County, Borough).

Party-based Statistics
  Display a list of political parties.
  Allow the user to select a party and view:
    - Number of MPs.
    - Vote statistics (Total, Average, Maximum).

Candidate Search
  Ask the user for a candidate's first name.
  Display the candidate's full name, constituency, and election results.

End Program
  Exit the system after the user selects the option to quit.

Functions:

welcome_age()
Purpose: Verifies the user's age before they can proceed with the program.
name: String, the user's name (converted to uppercase).
dob: Date of birth to calculate age.
Returns: Saves user data to CSV and ensures the user is 18+.

read_data()
Purpose: Reads the election data from "EditedData.csv".
Returns: Pandas DataFrame containing the election data.

RegionBased Class
Purpose: Provides methods to display constituencies based on regions and count the constituency types.
disp_consti(): Displays constituencies based on user-selected region and provides counts for different constituency types.

Party Class
Purpose: Handles party-related data like the number of MPs and vote statistics.
mp(): Displays the number of MPs for a selected party.
vote_count(): Displays the vote statistics (Total, Average, Maximum) for a selected party.

CandidateSearch Class
Purpose: Allows users to search for a candidate by first name and display related results.
search_candidate(): Searches for a candidate by first name and displays election results.

main_menu()
Purpose: Displays the main menu with different user options.

Reference list:
Alex The Analyst (2023). Filtering Columns and Rows in Pandas | Python Pandas Tutorials. [online] YouTube. Available at: https://www.youtube.com/watch?v=kB7FV-ijdqE 

edn (2018). how read csv, append new data, and write to a new csv with pandas. [online] Stack Overflow. Available at: https://stackoverflow.com/questions/51276232/how-read-csv-append-new-data-and-write-to-a-new-csv-with-pandas.

GeeksforGeeks. (2018). Python | Accessing Key-value in Dictionary. [online] Available at: https://www.geeksforgeeks.org/python-accessing-key-value-in-dictionary/.

GeeksforGeeks. (2018). Python | Pandas Index.value_counts(). [online] Available at: https://www.geeksforgeeks.org/python-pandas-index-value_counts/.

GeeksforGeeks. (2019). Indexing and Selecting Data with Pandas. [online] Available at: https://www.geeksforgeeks.org/indexing-and-selecting-data-with-pandas/.

Ismail Tasdelen (2023). Current Age Calculator by Date of Birth with Python. [online] Medium. Available at: https://ismailtasdelen.medium.com/current-age-calculator-by-date-of-birth-with-python-23c4b845cef4.

pandas.pydata.org. (n.d.). pandas.DataFrame.sum — pandas 1.4.1 documentation. [online] Available at: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.sum.html.

Zangiev, A. (2016). Python pandas check if dataframe is not empty. [online] Stack Overflow. Available at: https://stackoverflow.com/questions/36543606/python-pandas-check-if-dataframe-is-not-empty.











