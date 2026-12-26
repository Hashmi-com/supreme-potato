def print_numbers(number):
    if number == 0:
        return
    else:
        print(number)
        print_numbers(number - 1)
print_numbers(5)