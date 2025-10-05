import pandas

def make_statement(statement, decoration):
    """Emphasises headings by adding decoration at the start and end"""
    print(f"{decoration * 3} {statement} {decoration * 3}")

def string_check(question, valid_answers=('yes', 'no'), num_letters=1):
    """Checks the users enter the full word or the first letter of a word from a list of valid responses"""
    while True:
        response = input(question).lower().strip()
        for item in valid_answers:
            # check if response is the entire word
            if response == item:
                return item
            # check if it's the first letter
            elif response == item[:num_letters]:
                return item
        print(f"Please choose an option from {valid_answers}")

def yes_no_check(question):
    """Checks that users enter yes / no / y / n"""
    # Reuse string_check for yes/no
    return string_check(question, valid_answers=("yes", "no"), num_letters=1)

def instructions():
    """displays instructions"""
    print()
    make_statement(statement="Instructions", decoration="👑")
    print("""
– Enter your budget
– For each product, enter:
  – Product name
  – Total price
  – Quantity (amount or size)
  – Unit type (e.g. grams, liters, units)

– The tool will calculate unit prices
– It will recommend the best value within your budget
    """)

def num_check(question, num_type, exit_code=None):
    """Checks users enter a positive integer/float or optional exit code"""
    if num_type == "integer":
        error = "Oops - please enter an integer more than zero"
        change_to = int
    else:
        error = "Oops - please enter a number more than zero"
        change_to = float

    while True:
        response = input(question).lower().strip()
        if response == exit_code:
            return response
        try:
            response = change_to(response)
            if response > 0:
                return response
            else:
                print(error)
        except ValueError:
            print(error)

# Main Routine

product_list = []
product_quantity = []
product_total_price = []
product_unit_price = []

product_dict = {
    "name": product_list,
    "quantity": product_quantity,
    "total_price": product_total_price,
    "unit_price": product_unit_price
}

# program main heading
make_statement(statement="Price comparison tool", decoration=" 👑 ")
print()

want_instructions = yes_no_check("Do you want to see the instructions? : ")
print()

if want_instructions == "yes":
    instructions()

my_budget = num_check("Please enter your budget: ", "float")
print(f"Your budget is: ${my_budget:.2f}")
print()


while True:
    print("Enter product details (or type 'xxx' to finish):")

    product_name = input("Product name: ")
    if product_name.lower() == "xxx":
        break

    quantity = num_check("Quantity (amount or size): ", "float")
    total_price = num_check("Total price: ", "float")

    unit_price = total_price / quantity

    product_list.append(product_name)
    product_quantity.append(quantity)
    product_total_price.append(total_price)
    product_unit_price.append(unit_price)


    product_list = pandas.DataFrame(product_dict)

print("\nProducts entered:")
for p in product_list:
    print(f"{p['name']}: {p['quantity']} units for ${p['total_price']:.2f} "
          f"(unit price: ${p['unit_price']:.2f})")

