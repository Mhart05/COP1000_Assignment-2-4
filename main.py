# input statements
salary = float(input("Enter the employee's salary:"))
numDependents = float(input("Enter the number of dependents:"))

# calculate taxes here
stateTax = salary * 0.065
federalTax = salary * 0.28
dependentDeduction = salary * 0.025 * numDependents
totalWithholding = stateTax + federalTax + dependentDeduction
takeHomePay = salary - totalWithholding
# output statements
print("State Tax: $" + str(salary * 0.065))
print("Federal Tax: $" + str(salary * 0.28))
print("Dependents: $" + str(salary * 0.025 * numDependents))
print("Salary: $" + str(salary))
print("Take Home Pay: $" + str(takeHomePay))