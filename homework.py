# Mini Task 1: Student Grade Checker
def show_grade(mark):
    if mark >= 80: 
        return "Distinction"
    elif mark >= 60:
        return "Merit"
    elif mark >= 40:
        return "Pass"
    else:
        return "Fail"
    
# uses a function
def get_mark(): 
    while True:
        try:
            # asks the user for a mark
            mark = int(input("Please enter your mark (0-100): "))
            
            # only accepts a number from 0 to 100
            if 0 <= mark <= 100: 
                return mark
            else:
                print("Only enter values between 0 and a 100")

        # Validation - does not crash if text is entered
        except ValueError: 
            print("Please enter a valid number")

student_mark = get_mark()
grade = show_grade(student_mark)

# displays the correct grade
print(f"Grade: {grade}") 


# Mini Task 2: Product Price Calculator
def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value > 0:
                return value
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_total(price, quantity):
    return price * quantity

shopping_list = {}

product = input("Enter the product name: ")
price = get_positive_float("Enter price (£): ")
quantity = get_positive_int("Enter quantity: ")

total = calculate_total(price, quantity)

print(f"Product: {product}")
print(f"Price: {price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total: {total:.2f}")

# Store in dictionary
shopping_list[product] = {
    "price": price,
    "quantity": quantity,
    "total": total
}

print("\nShopping List:")
print(shopping_list)