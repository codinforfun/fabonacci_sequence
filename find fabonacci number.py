def fab(number):
    if 2>=number:
        return 1
    else:
        return fab(number-1)+fab(number-2)
input1=int(input("enter a number: "))
number=fab(input1)
print("the fabonacci is:",number)
