print("SIMPLE CALCULATOR")

a = float(input("enter first number:"))
b = float(input("enter second number:"))


operation = input("choose operation:(+, -, *, /) = ")


if operation == "+":
    print("result = ", a + b)


elif operation == "-":
    print("result = ", a - b)

elif operation == "*":
    print("result = ", a * b)

elif operation == "/":
    if b != 0:
      print("result = ", a / b)

    else: 
        print("DIVISION BY 0 NOT ALLOWED")  


else:
     print("ERROR: INVALID SYMBOL ENTERED")    

