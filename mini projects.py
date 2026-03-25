def project1_employee():

    employees = []

   # Add Employee
    def add_employee():
         name = input("Enter name: ")
         age = int(input("Enter age: "))
         role = input("Enter role: ")
         salary = float(input("Enter salary: "))

         emp = {
            "name": name,
            "age": age,
            "role": role,
            "salary": salary
        }

         employees.append(emp)
         print("Employee added successfully!\n")


    # Display Employees
    def display_employees():
        if not employees:
            print("No employees found.\n")
            return

        print("\n--- Employee List ---")
        for i, emp in enumerate(employees):
            print(f"ID: {i}")
            print(f"Name: {emp['name']}")
            print(f"Age: {emp['age']}")
            print(f"Role: {emp['role']}")
            print(f"Salary: {emp['salary']}")
            print("-" * 20)


    # Update Employee
    def update_employee():
        display_employees()
        index = int(input("Enter employee ID to update: "))

        if 0 <= index < len(employees):
            print("Enter new details:")

            employees[index]["name"] = input("New name: ")
            employees[index]["age"] = int(input("New age: "))
            employees[index]["role"] = input("New role: ")
            employees[index]["salary"] = float(input("New salary: "))

            print("Employee updated successfully!\n")
        else:
            print("Invalid ID!\n")


    # Delete Employee
    def delete_employee():
        display_employees()
        index = int(input("Enter employee ID to delete: "))

        if 0 <= index < len(employees):
            employees.pop(index)
            print("Employee deleted successfully!\n")
        else:
            print("Invalid ID!\n")


    # Menu
    while True:
        print("\n===== Employee Management =====")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == '1':
            add_employee()
        elif choice == '2':
            display_employees()
        elif choice == '3':
            update_employee()
        elif choice == '4':
            delete_employee()
        elif choice == '5':
            break
        else:
            print("Invalid choice!\n")

#Mini Project 2 : Student Report Card

def get_grade(average):
    if average >= 90:
        return 'A+'
    elif average >= 80:
        return 'A'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'C'
    elif average >= 50:
        return 'D'
    else:
        return 'F'

def calculate_results(marks):
    total = sum(marks.values())
    average = total / len(marks)
    return total, average

def print_report_card(student):
    name = student['name']
    marks = student['marks']
    total, average = calculate_results(marks)
    grade = get_grade(average)

    print("=" * 40)
    print("        STUDENT REPORT CARD")
    print("=" * 40)
    print(f"  Student Name : {name}")
    print("-" * 40)
    print(f"  {'Subject':<20} {'Marks':>10}")
    print("-" * 40)
    for subject, mark in marks.items():
        print(f"  {subject:<20} {mark:>10}")
    print("-" * 40)
    print(f"  {'Total':<20} {total:>10}")
    print(f"  {'Average':<20} {average:>10.2f}")
    print(f"  {'Grade':<20} {grade:>10}")
    print("=" * 40)

#--- Student Data ---
student = {
    'name': 'Aanya Sharma',
    'marks': {
        'Mathematics': 88,
        'Science': 75,
        'English': 92
    }
}

print_report_card(student)


#Mini Project 3: Shopping Cart System

cart = []

def add_product(name, price, quantity):
    for item in cart:
        if item['name'].lower() == name.lower():
            item['quantity'] += quantity
            print(f"  ✅ Updated '{name}' quantity to {item['quantity']}")
            return
    cart.append({'name': name, 'price': price, 'quantity': quantity})
    print(f"  ✅ Added '{name}' to cart")

def remove_product(name):
    for item in cart:
        if item['name'].lower() == name.lower():
            cart.remove(item)
            print(f"  🗑️  Removed '{name}' from cart")
            return
    print(f"  ❌ '{name}' not found in cart")

def calculate_total():
    return sum(item['price'] * item['quantity'] for item in cart)

def display_cart():
    print("\n" + "=" * 55)
    print("           🛒  YOUR SHOPPING CART")
    print("=" * 55)

    if not cart:
        print("  Cart is empty!")
    else:
        print(f"  {'#':<4} {'Product':<18} {'Price':>8} {'Qty':>5} {'Subtotal':>10}")
        print("-" * 55)
        for i, item in enumerate(cart, 1):
            subtotal = item['price'] * item['quantity']
            print(f"  {i:<4} {item['name']:<18} ₹{item['price']:>7.2f} {item['quantity']:>5} ₹{subtotal:>9.2f}")
        print("-" * 55)
        print(f"  {'TOTAL BILL':>38}  ₹{calculate_total():>9.2f}")

    print("=" * 55)


print("\n📦 Adding products...\n")
add_product("Apple iPhone 15", 79999, 1)
add_product("USB-C Cable",       599, 2)
add_product("Phone Case",        349, 3)
add_product("Screen Guard",      199, 2)

display_cart()

print("\n🔄 Adding more USB-C Cables...\n")
add_product("USB-C Cable", 599, 1)

print("\n🗑️  Removing Phone Case...\n")
remove_product("Phone Case")

display_cart()

#Mini project 4: Login & User Validation

users = {
    "alice": "password123",
    "bob": "securepass",
    "charlie": "mypassword"
}

# Login input
username = input("Enter username: ")
password = input("Enter password: ")

# Validate credentials
if username in users and users[username] == password:
    print(f"✅ Welcome, {username}! Login successful.")
else:
   print("❌ Invalid username or password. Access denied.")


#Mini Project 5: Unique Visitor Counter

visitors = set()

# Add visitors (including duplicates)
visitors.add("Alice")
visitors.add("Bob")
visitors.add("Charlie")
visitors.add("Alice")   # duplicate
visitors.add("Bob")     # duplicate
visitors.add("Diana")

print("Unique visitors:", visitors)
print("Total unique visitors:", len(visitors))

#Mini Project 6: String Formatter Tool

name = "Sharon"
product = "Laptop"

# Formatted sentence
print(f"Hello, {name}! You have ordered a {product}.")
print("Hello, {}! You have ordered a {}.".format(name, product))

# Padded output (width = 20)
print("\n--- Padded Output ---")
print(f"{'Left':<20}|")   # Left-aligned
print(f"{'Right':>20}|")  # Right-aligned
print(f"{'Center':^20}|") # Center-aligned

# Applied to name and product
print("\n--- Name & Product Padded ---")
print(f"{'Name:':<10} {name:<20}")
print(f"{'Product:':<10} {product:<20}")


#Mini Project 7: Bank Account System

account = {}

def create_account(name, balance=0):
    account["name"] = name
    account["balance"] = balance
    print(f"Account created for {name} | Balance: ₹{balance:,}")

def deposit(amount):
    if amount <= 0:
        print("Amount must be positive.")
        return
    account["balance"] += amount
    print(f"+ Deposited ₹{amount:,} | New balance: ₹{account['balance']:,}")

def withdraw(amount):
    if amount <= 0:
        print("Amount must be positive.")
        return
    if amount > account["balance"]:
        print("Insufficient funds!")
        return
    account["balance"] -= amount
    print(f"- Withdrew ₹{amount:,} | New balance: ₹{account['balance']:,}")

def check_balance():
    print(f"Account: {account['name']} | Balance: ₹{account['balance']:,}")

# Simulation
create_account("Sharon", 1000)
deposit(500)
withdraw(200)
withdraw(2000)   # fails
check_balance()

#Mini Project 8: Voting System

votes = {
    "Alice": 0,
    "Bob": 0,
    "Charlie": 0,
    "Diana": 0
}

def cast_vote(candidate):
    if candidate in votes:
        votes[candidate] += 1
        print(f"Vote cast for {candidate}.")
    else:
        print(f"{candidate} is not a valid candidate.")

def display_results():
    print("\n--- Vote Tally ---")
    total = sum(votes.values())
    for candidate, count in votes.items():
        pct = (count / total * 100) if total > 0 else 0
        print(f"  {candidate:<10} {count} votes  ({pct:.1f}%)")
    print(f"  Total: {total} votes")

def display_winner():
    if all(v == 0 for v in votes.values()):
        print("No votes cast yet.")
        return
    winner = max(votes, key=votes.get)
    print(f"\nWinner: {winner} with {votes[winner]} votes!")

# Simulation
cast_vote("Alice")
cast_vote("Alice")
cast_vote("Bob")
cast_vote("Charlie")
cast_vote("Alice")
cast_vote("Bob")
cast_vote("Diana")
cast_vote("Zeus")     # invalid

display_results()
display_winner()

#Mini Project 9: Course Enrollement System

students = {}

def add_student(name, courses):
    if name in students:
        print(f"{name} is already enrolled.")
        return
    students[name] = list(courses)
    print(f"Added {name} with courses: {courses}")

def add_course(name, course):
    if name not in students:
        print(f"Student {name} not found.")
        return
    if course in students[name]:
        print(f"{name} is already enrolled in {course}.")
        return
    students[name].append(course)
    print(f"Added {course} to {name}'s courses.")

def remove_course(name, course):
    if name not in students or course not in students[name]:
        print("Student or course not found.")
        return
    students[name].remove(course)
    print(f"Removed {course} from {name}'s courses.")

def display_student(name):
    if name not in students:
        print(f"Student {name} not found.")
        return
    courses = students[name]
    print(f"\nStudent : {name}")
    print(f"Courses : {', '.join(courses) if courses else 'None'}")
    print(f"Total   : {len(courses)} course(s)")

def display_all():
    print("\n--- All Students ---")
    for name, courses in students.items():
        print(f"  {name:<12} → {courses}")

add_student("Alice", ["Math", "Physics"])
add_student("Bob",   ["English", "History", "Art"])
add_course("Alice", "Chemistry")
remove_course("Bob", "Art")
display_student("Alice")
display_all()

#Minor Project 10: Number Utility Tool

def to_bases(n):
    if not isinstance(n, int) or n < 0:
        print("Base conversion requires a non-negative integer.")
        return
    print(f"Decimal     : {n}")
    print(f"Binary      : {bin(n)}")   # 0b prefix
    print(f"Octal       : {oct(n)}")   # 0o prefix
    print(f"Hexadecimal : {hex(n).upper()}")  # 0X prefix

def format_number(n):
    print(f"With commas : {n:,}")
    print(f"Scientific  : {n:.4e}")
    print(f"Fixed 2 dp  : {n:.2f}")

def number_info(n):
    print(f"\n--- Number Utility: {n} ---")
    to_bases(n) if isinstance(n, int) and n >= 0 else None
    print()
    format_number(n)

number_info(255)
print()
number_info(1000000)
print()
number_info(3.14159)
