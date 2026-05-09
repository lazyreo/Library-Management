class Person:
    persons_detail = []
    persons = []

    def __init__(
             self,
        name,
        description,
        acc_balance,
        books_owned

    ):
        self.name = name
        self.description = description
        self.acc_balance = acc_balance
        self.books_owned = books_owned
        self.persons_detail.append([self.name, self.description, self.acc_balance, self.books_owned])
        self.persons.append(self)

    @classmethod
    def show_persons(cls):
        for s_no, person in enumerate(cls.persons):
            print (f"{s_no + 1}. {person.name} is {person.description}\nAccount Balance: {person.acc_balance}\nBooks Owned: {[book.title for book in person.books_owned]}\n")


    @classmethod
    def select_person(cls):
        Person.show_persons()
        while True:
            sr_no_of_person = input("Enter the serial number of the person you wish to be: ")
            try:
                sr_no_of_person = int(sr_no_of_person)
                if sr_no_of_person not in range(1, len(cls.persons)+ 1):
                    print("The entered serial number does not exist. Try another!")
                    continue
                selected_person = cls.persons[sr_no_of_person - 1]
                print(f"You are now, {selected_person.name}")
                return selected_person
            except ValueError:
                print("Please enter a number.\n")