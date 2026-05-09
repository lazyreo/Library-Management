from book import Book
from person import Person


book1 = Book("The Alchemist", "Paulo Coelho", 400, "Fiction / Philosophical")
book2 = Book(
    "Atomic Habits", "James Clear", 700, "Self-help / Personal Development"
)
book3 = Book(
    "Harry Potter and the Philosopher's Stone", "J. K. Rowling", 500, "Fantasy"
)
book4 = Book(
    "Rich Dad Poor Dad", "JRobert T. Kiyosaki", 600, "Finance / Self-help"
)
book5 = Book("To Kill a Mockingbird", "Harper Lee", 500, "Classic / Fiction")

person1 = Person("Rowin", "a middle - class 15 y/o boy", 1200, [])
person2 = Person("Jerry", "a 40 y/o successful bussiness man", 10000, [])
person3 = Person("Radhika", "a 18 y/o independent woman", 4000, [])

def select_action(user, switch, buy, return_book):
    while True:
        action = input(f"""
What you want to do?
>Switch  to a Differen Person (switch)
>Buy a book for {user.name} (buy)
>Return a book of {user.name} (return)
""")
        if action.strip().lower() == "switch":
            switch()
        elif action.strip().lower() == "buy":
            buy(user)
        elif action.strip().lower() == "return":
            return_book(user)
        else:
            print("Invalid Action. Try Another!")


current_user = Person.select_person()
while True:
    selected_action = select_action(current_user, Person.select_person, Book.buy_book, Book.return_book)