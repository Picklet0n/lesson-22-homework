print("Enter numbers below to create a tuple. Enter 'stop' when you are done.")

n = True
placeholder = []
product = 1

while n == True:
    x = input("Enter a number here: ")
    if x == "stop":
        n = False
        placeholder = tuple(placeholder)
    else:
        placeholder.append(x)

for numbers in range(len(placeholder)):
    num = placeholder[numbers]
    product *= int(num)

print(product)

