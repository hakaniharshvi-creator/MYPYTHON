number=int(input("enter a number:"))

original=number
sum=0
order=len(str(number))

while number > 0:
    digit=number%10
    sum+=digit**order
    number=number//10 
if sum==original:
    print("armstrong")
else:
    print("not an armstrong ")        