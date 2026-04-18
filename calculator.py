print(f"Welcome to our calculator")
print(f"what should we do today")
print(f"1: sum")
print(f"2: substraction")
print(f"3: division")
print(f"4: multiple")

while True :
    user = input("which one you wanna do?(or write q to stop) ")
    if user == 'q':
        break
    num = int(input("first number: "))
    num1 = int(input("second number: "))
    if user == '1':
        sum = num + num1
        print(f"{num} + {num1} = {sum}")
    elif user == '2':
        if num > num1 :
            sub = num - num1 
            print(f"{num} - {num1} = {sub}")
        else:
            sub = num1 - num
            print(f"{num1} - {num} = {sub}")
    elif user == '3':
        if user == 0:
            print(f"you cant divide by 0")
        else:
            div = num / num1
            print(f"{num} / {num1} = {div}")
    elif user == '4':
        mult = num * num1
        print(f"{num} * {num1} = {mult}")
    else:
        print("Error")