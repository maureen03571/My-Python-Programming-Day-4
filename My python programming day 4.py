num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
num3=int(input("Enter third number: "))
average=(num1+num2+num3)/3
print("The average of three numbers is:",average)
if average>70:
    print("A")
elif average>60:
    print("B")
elif average>50:
    print("C")
elif average>40:
    print("D")
else:
    print("F")
    