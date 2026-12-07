
import numpy as np

rng = np.random.default_rng()

# Employee names
employees = np.array([
    "Raj", "Amit", "Priya", "Neha", "Rahul"
])

# 1. Arrays
salary = np.array([
    25000, 30000, 35000, 40000, 45000
])

# 2. Broadcasting
updated_salary = salary * 1.10

# 3. Matrix Operations
# Rows: Departments
# Columns: Basic salary and bonus
department_salary = np.array([
    [50000, 5000],
    [70000, 7000],
    [90000, 9000]
])

# 4. Linear Algebra
# Basic salary + allowance = 30000
# Basic salary - allowance = 20000
a = np.array([
    [1, 1],
    [1, -1]
])

b = np.array([30000, 20000])

# 5. Random Numbers
ratings = rng.integers(1, 6, size=5)

while True:

    print("\nEMPLOYEE MANAGEMENT SYSTEM")
    print("1. View Employees")
    print("2. Salary Statistics")
    print("3. Salary Increment")
    print("4. Department Salary")
    print("5. Salary Calculation")
    print("6. Performance Ratings")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        for name, sal in zip(employees, salary):
            print(name, "-", sal)

    elif choice == "2":

        print("Total Salary:", np.sum(salary))
        print("Average Salary:", np.mean(salary))
        print("Highest Salary:", np.max(salary))
        print("Lowest Salary:", np.min(salary))

    elif choice == "3":

        for name, sal in zip(employees, updated_salary):
            print(name, "-", round(sal, 2))

    elif choice == "4":

        total = department_salary @ np.ones(2)

        print("Department Salary:", total)
        print("Total Expense:", np.sum(total))

    elif choice == "5":

        result = np.linalg.solve(a, b)

        print("Basic Salary:", result[0])
        print("Allowance:", result[1])

    elif choice == "6":

        for name, rating in zip(employees, ratings):
            print(name, "-", rating, "/ 5")

    elif choice == "7":

        print("Thank you!")
        break

    else:

        print("Invalid choice. Try again.")
