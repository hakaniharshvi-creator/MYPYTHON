number=int(input("enter a number:"))

original=number
reverse=0

while number>0:
    digit=number%10
    reverse=reverse*10+digit
    number=number//10
if original == reverse:
    print("palindrome number" )  
else:
    print("not a palindrome number")