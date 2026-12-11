n=int(input("Enter Marks: "))

if n>=85 and n<=100:
    print("A")
elif n>=70 and n<84:
    print("B")
elif n>55 and n<69:
    print("C")
elif n>40 and n<54:
    print("D")
elif n<40:
    print("Fail")
else:
    print("Enter Valid Marks")


