#TASK 1:INPUT,VARIABLES & CONDITIONS
#Write a program that:  
        #Takes name,age and marks from the user

def task1():
# Get user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    marks = float(input("Enter your marks: "))

    print("\n============================")
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Marks: {marks}")

    # Check Minor or Adult
    if age >= 18:
        print("Status: Adult")
    else:
        print("Status: Minor")

    # Grade system
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 50:
        grade = "C"
    else:
        grade = "Fail"

    print(f"Grade: {grade}")
    print("============================")
#task1()

#TASK 2:LOOP + LOGIC
#Print all numbers btwn 1 and 30(for number in ranger(1,30)):
#Print only numbers divisible by 3 (hint: use modulus) if (number % 3 == 0)
#Count how many numbers are divisible by 3
# Count variable
def task2():
    count = 0

    for number in range(1, 31):
        print(number)

    print("Numbers between 1 and 30 divisible by 3:\n")

    for number in range(1, 31):  # 31 because last number is excluded
        if number % 3 == 0:
            print(number)
            count += 1

    print("\n======================")
    print(f"Total numbers divisible by 3: {count}")
    print("======================")

#task2()

#TASK3:STRINGS
def task3():
    text = input("Enter a string: ")

    # Remove spaces (optional but improves accuracy)
    clean_text = text.replace(" ", "")

    # 1. Number of characters
    num_chars = len(clean_text)

    # 2. Count vowels
    vowels = "aeiouAEIOU"
    vowel_count = 0

    for char in clean_text:
        if char in vowels:
            vowel_count += 1

    # 3. Palindrome check
    # convert to lowercase for proper comparison
    lower_text = clean_text.lower()

    if lower_text == lower_text[::-1]:
        palindrome_result = "Palindrome"
    else:
        palindrome_result = "Not a palindrome"

    # Output results
    print("\n========================")
    print("Original Text:", text)
    print("Characters:", num_chars)
    print("Vowels:", vowel_count)
    print("Palindrome:", palindrome_result)
    print("========================")

#task3()

#TASK 4:FUNCTIONS
#Create a list of 5 integers
#Write a function that:
    #Returns the largest number
    #Returns the sum of all elements
def task4():
    numbers = [-67, 130, 45, 23, 89]

    def get_largest(lst):
        return max(lst)

    def get_smallest(lst):
        return min(lst)

    def get_sum(lst):
        return sum(lst)

    print("Numbers:", numbers)
    print("Largest:", get_largest(numbers))
    print("Smallest:", get_smallest(numbers))
    print("Sum:", get_sum(numbers))

#task4()

#TASK 5:DICTIONARIES
#Create a dictionary called student with the following keys:name age marks 
# Tasks:Update marks & Add grade
#Loop and print all key–value pairs
def task5():
    student = {
        "name": "Neepe",
        "age": 22,
        "marks": 29.78
    }

    # Update marks
    student["marks"] = 79.999

    # Add grade based on marks
    if student["marks"] >= 90:
        student["grade"] = "A"
    elif student["marks"] >= 75:
        student["grade"] = "B"
    elif student["marks"] >= 50:
        student["grade"] = "C"
    else:
        student["grade"] = "Fail"

    # Loop and print key-value pairs
    print("\n========================")
    print("Student Information:")
    for key, value in student.items():
        print(f"{key.capitalize()}: {value}")
    print("========================")
#task5()

#TASK 6:OOP (Encapsulation Light)
#Create a BankAccount class:
# Private variable __balance
#Methods:deposit(amount) withdraw(amount) (no negative balance) get_balance()
#Create one object and perform operations.

def task6():

    class BankAccount:
        # initialize the class
        def __init__(self):
            self.__balance = 500000 # private variable

        def deposit(self, amount):
            self.__balance += amount
            print("Deposited:", amount)

        def withdraw(self, amount):
            if amount > self.__balance:
                print("Insufficient balance. Cannot withdraw:", amount)
            else:
                self.__balance -= amount
                print("Withdrawn:", amount)

        def get_balance(self):
            return self.__balance


    # Create object
    account = BankAccount()

    # Perform operations
    account.deposit(1000000)
    account.withdraw(650761)
    account.withdraw(150000)

    print("Final Balance:", account.get_balance())


#task6()

#Task 7: FIBONACCI SEQUENCE
#IMPLEMENT A FUNCTION THAT TAKES A NUMBER N AS INPUT AND RETURNS THE FIRST N NUMBERS IN THE FIBONACCI SEQUENCE.
def task7():
    def fibonacci(n):
        sequence = []
        a, b = 3, 9
        for _ in range(n):
            sequence.append(a)
            a, b = b, a + b
        return sequence

    n = int(input("Enter the number of Fibonacci numbers to generate: "))
    print("Fibonacci Sequence:", fibonacci(n))

task7()

