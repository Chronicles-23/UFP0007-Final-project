# This is my final project
# I have chosen option B for my final project.
# This is my third commit for testing.

#This is the parent code
class Equipment:
    def __init__(self, name, amount):
        self.name = name
        self.amount_borrowed = amount
        self.new_amount = amount

    def display_info(self):
        print(f"Name of item: {self.name}")
        print(f"Amount of items borrowed: {self.amount_borrowed}")

    def update_amount(self, new_amount):
        self.amount_borrowed = new_amount
        print(f"Amount of {self.name} available is {self.amount_borrowed}")

    def lend_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("Items lent must be at least 1.")
        if count > self.available_amount:
            raise ValueError(
                f"Only {self.available_amount} of {self.name} available to lend."
            )
        self.available_amount -= count

    def return_items(self, count: int = 1) -> None:
        if count <= 0:
            raise ValueError("Items returned must be at least 1.")
        if self.available_amount + count > self.total_amount:
            raise ValueError(
                f"Cannot return {count}; exceeds total stock of {self.total_amount}."
            )
        self.available_amount += count
class LabEquipment(Equipment):
    def __init__(self, name, amount, lab_name):
        super().__init__(name, amount)
        self.lab_name = lab_name

    def display_lab_info(self):
        print(f"Lab Name: {self.lab_name}")

class Laptop(Equipment):
    def loan_days(self) -> int:
        return 7
class Mouse(Equipment):
    def loan_days(self) -> int:
        return 7
class Keyboard(Equipment):
    def loan_days(self) -> int:
        return 7
class Projector(Equipment):
    def loan_days(self) -> int:
        return 7
Class HDMI_Cable(Equipment):
    def loan_days(self) -> int:
        return 7
#input and output
