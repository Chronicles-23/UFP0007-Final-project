# This is my final project
# I have chosen option B for my final project.

import csv
equipment_file = "equipment.csv"
loaner_file = "Loaner_Details.csv"
#This is the parent code and this is more about the user interface
class Equipment:
    def __init__(self, name, amount):
        self.name = name             #These are my attributes
        self.amount_borrowed = amount
        self.amount_available = amount

    def display_info(self):
        print(f"Name of item: {self.name}")
        print(f"Amount of items borrowed: {self.amount_borrowed}")

    def update_amount(self, new_amount):
        self.amount_borrowed = new_amount #These are my attributes
        print(f"Amount of {self.name} available is {self.amount_borrowed}")#new amount of items borrowed

    def lend_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("You must lend at least 1 item.")
        if count > self.amount_available:
            raise ValueError(
                f"Only {self.amount_available} of {self.name} available to lend."
            )
        self.amount_available -= count #subtraction

    def return_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("You must return at least 1 item.")
        if self.amount_available + count > self.amount_borrowed:
            raise ValueError(
                f"Cannot return {count}, because it exceeds the total amount of {self.amount_borrowed}."
            )
        self.amount_available += count #addition

#This is the child code and about all the lab equipment
class LabEquipment(Equipment):
    def __init__(self, name, amount):
        super().__init__(name, amount)

class Laptop(Equipment):
    def loan_days(self) -> int:
        return 30
class Mouse(Equipment):
    def loan_days(self) -> int:
        return 30
class Keyboard(Equipment):
    def loan_days(self) -> int:
        return 30
class Projector(Equipment):
    def loan_days(self) -> int:
        return 30
class HDMI_Cable(Equipment):
    def loan_days(self) -> int:
        return 30
    
#This is child code and its about the loaners details
class Loaner:
    def __init__(self, name, student_id, date_borrowed, date_returned):
        self.name = name                                               #These are my attributes
        self.student_id = student_id
        self.date_borrowed = date_borrowed
        self.date_returned = date_returned
        self.equipment_borrowed = []
        self.overdue_equipment = []

    def display_loaner_info(self):
        print(f"Loaner Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Date Borrowed: {self.date_borrowed}")
        print(f"Date Returned: {self.date_returned}") 
        #print(f"Over")      
#input and output

def main():
    
    while True:
        print("\n MDX Lab Equipment Loan System ")
        print("1. View Equipment")
        print("2. Lend Equipment")
        print("3. Return Equipment")
        print("4. Check Overdue Loans")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            LabEquipment(Equipment)
        elif choice == "2":
            LabEquipment(Equipment).display_loaner_info()
        elif choice == "3":
            Loaner(Loaner).display_loaner_info()
        elif choice == "4":
            Loaner(Loaner).display_loaner_info()
        elif choice == "5":
            print("Saving and exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

 