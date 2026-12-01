
# Personal Expense Tracker

## About Project
This is a Python command-line application that helps users manage their daily expenses.

Users can add expenses, view records, filter expenses by category, and calculate total spending.

## Features
- Add new expenses
- View all expenses
- Filter expenses by category
- Calculate category-wise totals
- Calculate overall expenses
- Save expenses in CSV file
- Validate dates and amounts
- Handle invalid user inputs

## Technologies Used
- Python 3
- CSV Module
- File Handling
- Dictionaries
- While Loops
- Functions
- Datetime Module

## Project Structure

Project-03/
- main.py
- expenses.csv
- README.md

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

python main.py

## Sample Categories
- Food
- Travel
- Education
- Bills
- Entertainment

## Data Storage
All expenses are stored in expenses.csv.

The data remains saved even after closing and restarting the program.

## CSV Data
The CSV file contains 10 sample expense records using fictional data.

## Problem Fixed
Fixed the extra blank lines issue while writing CSV files on Windows by using newline="".

Added date and amount validation to prevent invalid expense records.

## Author
Abhi
