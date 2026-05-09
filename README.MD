# Library Management System

A simple console-based library management system built in Python. This project allows users to simulate buying and returning books from a library using different user profiles with account balances.

## Features

- **Multiple Users**: Switch between different user profiles (e.g., Rowin, Jerry, Radhika) each with their own account balance and owned books.
- **Book Inventory**: Browse available books with details like title, author, genre, and price.
- **Buy Books**: Purchase books if you have sufficient account balance.
- **Return Books**: Return owned books and receive half the purchase price back.
- **Account Management**: Track account balances and owned books for each user.

## How to Run

1. Ensure you have Python installed on your system (Python 3.x recommended).
2. Clone or download this repository.
3. Navigate to the project directory in your terminal.
4. Run the main script:
   ```
   python main.py
   ```

## Usage

- When the program starts, select a user by entering the corresponding serial number.
- Choose an action:
  - **switch**: Switch to a different user.
  - **buy**: Browse and purchase available books.
  - **return**: Return a book you own and get half the price back.
- Follow the on-screen prompts to interact with the system.

## Requirements

- Python 3.x

## Project Structure

- `main.py`: The main entry point of the application.
- `book.py`: Contains the Book class with methods for buying, returning, and displaying books.
- `person.py`: Contains the Person class for managing user profiles.
- `README.MD`: This file.

## Example Interaction

```
What you want to do?
>Switch to a Different Person (switch)
>Buy a book for Rowin (buy)
>Return a book of Rowin (return)
buy

Available Books:
1. The Alchemist by Paulo Coelho
Genre: Fiction / Philosophical
Price: 400

2. Atomic Habits by James Clear
Genre: Self-help / Personal Development
Price: 700

...

Account Balance: 1200

Enter the serial number of the book you wish to buy: 1

Account Balance: 800
Books Owned: ['The Alchemist']
```

## Contributing

Feel free to fork this project and submit pull requests for improvements or additional features.

## License

This project is open-source and available under the MIT License.