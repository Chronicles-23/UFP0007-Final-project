# This is my final project
# I have chosen option B for my final project.
# This is my third commit for testing.

#This is the parent code
from pyclbr import Class


class Equipment:
    def __init__(self, name, amount):
        self.name = name
        self.amount_borrowed = amount
        self.amount_available = amount

    def display_info(self):
        print(f"Name of item: {self.name}")
        print(f"Amount of items borrowed: {self.amount_borrowed}")

    def update_amount(self, new_amount):
        self.amount_borrowed = new_amount
        print(f"Amount of {self.name} available is {self.amount_borrowed}")

    def lend_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("You must lend at least 1 item.")
        if count > self.amount_available:
            raise ValueError(
                f"Only {self.amount_available} of {self.name} available to lend."
            )
        self.amount_available -= count

    def return_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("You must return at least 1 item.")
        if self.amount_available + count > self.amount_borrowed:
            raise ValueError(
                f"Cannot return {count}, because it exceeds the total amount of {self.amount_borrowed}."
            )
        self.amount_available += count
class LabEquipment(Equipment):
    def __init__(self, name, amount, lab_name):
        super().__init__(name, amount)
        self.lab_name = lab_name

    def display_lab_info(self):
        print(f"Lab Name: {self.lab_name}")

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
#input and output
