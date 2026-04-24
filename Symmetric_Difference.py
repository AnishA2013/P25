print("This program calculates the symmetric difference of two sets of numbers.")

while True:

    x = eval(input("Enter a set of any numbers separated by commas: "))
    y = eval(input("Enter another set of any numbers separated by commas: "))
    symmetric_difference = set(x).symmetric_difference(set(y))

    print("The symmetric difference of the two sets is:", symmetric_difference)
    choice = input("Do you want to calculate the symmetric difference of another two sets? (yes/no): ")
    if choice.lower() == "yes":
        continue
    else:
        print("Thank you for using the program. Goodbye!")
        break
