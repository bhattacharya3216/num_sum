data = input("Enter a line of numbers - separate them with spaces: ")
list = data.split()
total = 0
try:
    for num in list:
        total += float(num)
    print("The total is:", total)
except:
    print(num, "is not a number.")