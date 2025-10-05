
def make_statement(statement, decoration):
    """Emphasises headings by adding decoration
     at the start and end"""

    print(f"{decoration * 3} {statement} {decoration * 3}")

def yes_no_check(question):
    """Checks that users enter yes / no / y / n"""

    while True:

        response = input(question).lower()

        if response == "y" or response == "yes":
            return "yes"
        elif response == "n" or response == "no":
            return "no"

        print(f"Please answer yes / no (y / n)")

def string_check(question, valid_answers=('yes', 'no'),
                 num_letters=1):
    """Checks the users enter the full word
    or the first letter of a word from a list of valid responses"""

    while True:

        response = input(question).lower()

        for item in valid_answers:

            # check if response is the entire word
            if response == item:
                return item

            # check if it's the first letter
            elif response == item[:num_letters]:
                return item

        print(f"Please choose an option from {valid_answers}")

def instructions():
    """Displays instructions"""

    print()

    make_statement(statement="Instructions", decoration="ℹ👑")

    print("""
- Recipe name
- serving size
- List each ingredient
- the amount of the ingredient needed (g / Kg) (ml / L)
    """)

def int_check(question):
    """Checks users enter an integer between two values"""

    error = f"Oops - please enter an integer."

    while True:

        try:
            # Return the response if it's an integer
            response = int(input(question))

            return response

        except ValueError:
            print(error)

def num_check(question, num_type, exit_code=None):
    """checks users enter an integer / float that is more them
    zero(or the optional exit code)"""

    if num_type == "integer":
        error = "Oops- please enter an integer more than zero"
        change_to = int
    else:
        error = "Oops - please enter a number"
        change_to = float

    while True:
        response = input(question).lower()

        # check for the exit code
        if response == exit_code:
            return response

        try:
            # change the response to an integer and check that it's more than zero
            response = change_to(response)

            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)
# Main Routine goes here

print()
want_instructions = yes_no_check("Do you want to see the instructions? ")
print()

if want_instructions == "yes":
    instructions()


    my_budget = num_check("please enter your budget : ", "float")

    print(f"your budget is : {my_budget} ")
    print()

