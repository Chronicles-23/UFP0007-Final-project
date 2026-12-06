# Test Plan
MDX LAB EQUIPMENT LOAN SYSTEM - TEST PLAN

Test 1: Viewing equipment availability (Normal)
- Input: Run Lab Equipment.py, enter 1 at the menu, equipments.csv has Laptop with total 30 and all available
- Expected: 30 available 
- Actual: 30
- Result: Pass

Test 2: Lending a valid quantity of equipment (Normal)
- Input: Enter 2, name "Alice", student ID "M012345", equipment "laptop", date borrowed "06-12-2026", quantity 1. And it must update in Loaner_Details.csv.
- Expected: Reduces Laptop amount_available from 30 to 29 and Loaner_Details.csv should update
- Actual: 29 laptops available but Loaner_Details does not update
- Result: Fail

Test 3: Lending more items than available or zero/negative quantity (Invalid)
- Input: Enter a number out side the boundaries of 0-30 when only 30 laptops are available
- Expected: Catches ValueError cleanly without crashing, prints an error message, and keeps amount_available the same.
- Actual: "Please enter a valid number"
- Result: Pass

Test 4: Returning borrowed equipment (Normal)
- Input: Enter 3, student ID "M00123", equipment "Laptop", date returned "06-12-2026", and quantity to 1
- Expected: Increases Laptop amount_available and updates date_returned on the matching loan record
- Actual: It does not update and crashes
- Result: Fail

Test 5: Returning more items than total stock or entering non-numeric quantity (Invalid / Boundary)
- Input: Enter 3 and type "abc" for date returned.
- Expected: Except ValueError without crashing 
- Actual: Does not show ValueError and crashes
- Result: Fail

Test 6: Checking overdue loans (Normal)
- Input: Enter 4 when loaner_list contains an unreturned loan past its loan period and a returned loan
- Expected: Lists the overdue unreturned loan and ignores already-returned loans
- Actual: Does not show any records
- Result: Fail

Test 7: Entering an invalid menu option (Invalid)
- Input: Run Lab Equipment.py, type 9 or x at the menu prompt
- Expected: Prints "Invalid choice. Please enter a number from 1 to 5." and displays the menu again
- Actual: It shows a ValueError
- Result: Pass

Test 8: Exiting the program and saving changes (Normal)
- Input: Complete a loan or return, then enter 5 to exit
- Expected: Prints "Saving and exiting. Goodbye!", saves updates to equipments.csv and Loaner_Details.csv, and stops the program
- Actual: The outputs the message
- Result: Pass
