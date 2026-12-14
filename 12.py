a=float(input("Enter 1st side: "))
b=float(input("Enter 2nd side: "))
c=float(input("Enter 3rd side: "))

if a<=0 or b<=0 or c<=0:
    print("Negative and 0 are not allowed")
elif a+b<c or a+c<b or b+c<a:
    print("This is not a valid triangle")   
else:
    print("Valid Triangle sides") 
if a == b == c:
    print("Equilateral Triangle")
elif a == b or b == c or a == c:
    print("Isosceles Triangle")
else:
    print("Scalene Triangle")
