class Book():
    books = []

    def __init__(self, title, author, price, genre):
        self.title = title
        self.author = author
        self.price = price
        self.genre = genre
        self.books.append(self)

    @classmethod
    def buy_book(cls, user):
        books_in_detail = cls.books_in_detail()
        cls.show_books(books_in_detail)
        print(f"\nAccount Balance: {user.acc_balance}\n")
        selected_book = cls.select_book("buy", cls.books)
        if selected_book.price > user.acc_balance:
            print("You don't have enough money to buy the book!")
        else:
            cls.books.remove(selected_book)
            user.books_owned.append(selected_book)
            user.acc_balance -= selected_book.price
            print(f"""
    Account Balance: {user.acc_balance}
    Books Owned: {[book.title for book in user.books_owned]}""")

    @classmethod
    def return_book(cls,  user):
        if not user.books_owned:
            print("There's no book to return!")
        else:
            cls.show_books(user.books_owned, True)
            selected_book = cls.select_book(
                "return", user.books_owned)
            cls.books.append(selected_book)
            user.books_owned.remove(selected_book)
            user.acc_balance += selected_book.price / 2
            print(f"""
    Account Balance: {user.acc_balance}
    Books Owned: {[book.title for book in user.books_owned]}""")

    @classmethod
    def show_books(cls, list_of_books, show_half_price=False):
        if show_half_price:
            list_of_books = [
                f"{i.title}\nAmount Receivable: {i.price/2}" for i in list_of_books]
        for s_no, book in enumerate(list_of_books):
            print(f"{s_no+1}. {book}\n")

    @classmethod
    def select_book(cls, action, list_of_books):
        while True:
            sr_no_of_book = input(
                f"Enter the serial number of the book you wish to {action}: ")
            try:
                sr_no_of_book = int(sr_no_of_book)
                if sr_no_of_book not in range(1, len(cls.books) + 1):
                    print("The entered serial number does not exist. Try another!")
                    continue
                selected_book = list_of_books[sr_no_of_book - 1]
                return selected_book
            except ValueError:
                print("Please enter a number.\n")

    @classmethod
    def books_in_detail(cls):
        books_in_detail = []
        for book in cls.books:
            books_in_detail.append(
                f"{book.title} by {book.author}\nGenre: {book.genre}\nPrice: {book.price}")
        return books_in_detail
