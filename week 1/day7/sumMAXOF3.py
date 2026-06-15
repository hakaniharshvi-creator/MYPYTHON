def maximum():
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    c=int(input("enter third number:"))

    if a>=b and a>=c:
        print("a is the maximum")
    elif b>=c and b>=a:
       print("b is the maximum")
    else:
        print("c is the maximum")
maximum()
    