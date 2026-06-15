#count number of times fruit is repeated in list 

fruits=["apple", "banana","cherry", "apple", "banana", "guava", "apple"]

count_fruit=input("enter fruit name that we want to count:")

count=0

for fruit in fruits:
    if fruit == count_fruit:
        count+=1
print(count)

