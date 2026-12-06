# This is my final project
# I have chosen option B for my final project.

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

    def lend_items(self, count: int = 1) :
        if count <= 0:
            raise ValueError("You must lend at least 1 item.")
        if count > self.amount_available:
            raise ValueError(
                f"Only {self.amount_available} of {self.name} available to lend."
            )
        self.amount_available -= count #subtraction

    def return_items(self, count: int = 1) :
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
    def __init__(self, name, student_id, date_borrowed, date_returned, equipment_name):
        self.name = name                                               #These are my attributes
        self.student_id = student_id
        self.date_borrowed = date_borrowed
        self.date_returned = date_returned
        self.equipment_borrowed = []
        self.overdue_equipment = []
        self.equipment_name = equipment_name

    def display_loaner_info(self):
        print(f"Loaner Name: {self.name}")
        print(f"Student ID: {self.student_id}")
        print(f"Date Borrowed: {self.date_borrowed}")
        print(f"Date Returned: {self.date_returned}") 
        #print(f"Over")      
#input and output

import csv

with open('equipments.csv') as csvfile:
    reader = csv.reader(csvfile)

with open('Loaner_Details.csv') as csvfile:
    reader = csv.reader(csvfile)

def main():
    with open('equipments.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        equipment_list = []
        for row in reader:
            item = LabEquipment(row["Equipment_name"], int(row["amount"]))
            item.amount_available = int(row["amount_available"])
            equipment_list.append(item)

    with open('Loaner_Details.csv') as csv_file:
        reader = csv.DictReader(csv_file)
        loaner_list = []
        for row in reader:
            loaner = Loaner(
                row["Loaner_name"],
                row["Student_ID"],
                row["Date_borrowed"],
                row["Date_returned"],
                row["Equipment_name"])
            loaner_list.append(loaner)

    while True:
        print("\n MDX Lab Equipment Loan System ")
        print("1. View Equipment")
        print("2. Lend Equipment")
        print("3. Return Equipment")
        print("4. Check Overdue Loans")
        print("5. Exit")

        choice = input("Enter your choice between 1 and 5: ")

        if choice == "1": #view equipment
            print("\nAvailable equipment:")
            for t in equipment_list:
                print(f"{t.name}: {t.amount_available} available")
            
        elif choice == "2":  # lend equipment
            loaner_name = input("Enter your name: ")
            student_id = input("Enter student ID: ")
            equipment_name = input("Enter equipment name: ")
            date_borrowed = input("Enter date borrowed, in the format (dd-mm-yyyy): ")

            
            matched_item = None
            for t in equipment_list:
                if t.name.lower() == equipment_name.lower():
                    matched_item = t
                    break
            if matched_item is None:
                print(f"Equipment '{equipment_name}' not found.")
                continue

            try:
                amount = int(input("How many items to borrow? "))
                matched_item.lend_items(amount)
            except ValueError:
                print("Error: Please enter a valid number.")
                continue

            loaner = Loaner(loaner_name, student_id, date_borrowed, matched_item.name)
            loaner_list.append(loaner)
            print(f"Borrowed {amount} * {matched_item.name}. Remaining available: {matched_item.amount_available}")

        elif choice == "3":  # return equipment
            student_id = input("Enter student ID: ")
            equipment_name = input("Enter equipment name: ")
            date_returned = input("Enter date returned, in the format (dd-mm-yyyy): ")

            matched_item = None
            for t in equipment_list:
                if t.name.lower() == equipment_name.lower():
                    matched_item = t
                    return 
            if matched_item is None:
                print(f"Equipment '{equipment_name}' not found.")
                return

            try:
                amount = int(input("How many items to return? "))
                matched_item.return_items(amount)
            except ValueError:
                print("Error: Please enter a valid number.")
                return

            for loaner in loaner_list:
                if (
                    loaner.student_id == student_id
                    and loaner.equipment_name.lower() == equipment_name.lower()
                    and not loaner.date_returned
                ):
                    loaner.date_returned = date_returned
                    return

            print(f"Returned {amount} * {matched_item.name}. Now available: {matched_item.amount_available}")

        elif choice == "4": #check overdue loans
            name = input("Enter your name: ")
            student_id = input("Enter student ID: ")
            equipment_name = input("Enter equipment name: ")
            date_borrowed = input("Enter date borrowed, in the format (dd-mm-yyyy): ")
            date_returned = input("Enter date returned, in the format (dd-mm-yyyy): ")
            loaner = Loaner(name, 
                            student_id,
                            date_borrowed, 
                            date_returned, 
                            equipment_name)

            loaner.display_loaner_info()            

        elif choice == "5":
            print("Saving and exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()


