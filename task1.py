# 1st task
def check_number(num):
    if num > 7:
        print("Hello")
    elif num < 7:
        print("Bye")

#Terminal
try:
    number = int(input("Input a number: "))
    check_number(number)
except ValueError:
    print("Error!")


#2nd task
def check_name(name):
    if name == "John":
        print("Hello John")
    else:
        print("There is no such name")


name = input("Input a name: ")
check_name(name)

# 3rd task
def filter_multiples_of_three(arr):
    multiples = []
    for num in arr:
        if num % 3 == 0:
            multiples.append(num)
    print(multiples)

array_input = input("Input numbers separated by space: ")
array = [int(x) for x in array_input.split()]
filter_multiples_of_three(array)