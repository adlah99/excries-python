def print_msg(number):
    def printer():
        number=3
        print(number)
    printer()
    print(number)
print_msg(9)