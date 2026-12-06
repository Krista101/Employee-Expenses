expenses = [185.50, 72.25, 310.00, 48.75, 125.00]

#1. Display the first and last expense.
print("First expense: ", expenses[1])
print("Last expense: ",expenses[-1])

#2. The second expense was entered incorrectly. Change it from $72.25 to $82.25.
expenses[2] = 82.25

#3. Add a new expense of $95.50 to the end of the list.
expenses.append(95.50)

#4. Display the number of expenses.
print(expenses)

#5. Display the lowest and highest expense.
print("Lowest expense:", min(expenses))
print("Highest expense: ", max(expenses))


#6. Calculate the total expenses.
total = float(sum(expenses))

#7. Calculate the average expense.
length = len(expenses)
average = total / length

#8. Create a sorted copy of the list without changing the original list.
expensesCopy = expenses.copy()
expensesCopy.sort()

#9. Display the three lowest expenses using slicing
print(expenses[3], expenses[4], expenses[5])

