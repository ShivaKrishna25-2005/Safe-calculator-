#Error Handling
#Safe calculator

try:
    n1=float(input("enter first number!"))
    n2=float(input("enter second number!"))
    result=n1/n2
    print("Result:", result)
except ValueError:
    print("Invalid input!,enter numbers only!")
except ZeroDivisionError:
    print("cannot divide a number by zero!")
    
    
#OUTPUT
'''enter first number!ten
Invalid input!,enter numbers only!

enter first number!10
enter second number!0
cannot divide a number by zero!

enter first number!12
enter second number!3
Result: 4.0'''
