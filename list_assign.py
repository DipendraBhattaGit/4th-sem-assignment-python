
fruits=[]
n= int(input("num:"))

for i in range(0,n):
    fruit=input("enter fruit: ")
    fruits.append(fruit)

print(fruits)
search=input("search: ")
for i, fruit in enumerate(fruits):
    if fruit==search:
        print(search,"was found in",i,"position")

