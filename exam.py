variable1 = (input("if you are medicaly sick type y if not type n: "))

if (variable1 == "y"):
    print("you are allowed in")
else:
    variable2 = int(input("please type in your attendence percentage: "))
    if (variable2 > 75):
        print("you are allowed in because your attendence is above 75")
    else:
        print("you are not allowed in")
