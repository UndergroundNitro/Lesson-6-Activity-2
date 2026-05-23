a = 10
b = 12
c = 12
print(not(a == b))
print(not(b == c))
a = "Python"
b = "Coding"
if not a == b:
    print("The strings are not equal")

a = 4
b = 5
if not ((a == 1) == (b == 5)):
    print("Hello")

a = input("Enter a number: ")
a = int(a)
if not a % 2 == 0:
    print("The number is odd")