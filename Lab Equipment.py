# This is my final project
# I have chosen option B for my final project.
# This is my third commit for testing.

class Equipment:
    def __init__(self, name, amount):
        self.name = name
        self.amount_borrowed = amount
        self.new_amount = amount

    def display_info(self):
        print(f"Equipment Name: {self.name}")
        print(f"Amount borrowed: {self.amount_borrowed}")

    def update_amount(self, new_amount):
        self.amount_borrowed = new_amount
        print(f"Updated Amount for {self.name}: {self.amount_borrowed}")
