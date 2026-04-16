#maipulating existing list, appending the manipulated datas to a new list, all in one line.
# num= [1,2,3,4]
# square=[n*2 for n in num ] #list comprehension
# print(square)
#
# even=[n for n in num if n%2==0]
# print(even)
#

fruits= ["apple", "banana", "mango"]
upper_fruits=[i.upper() for i in fruits]
print(upper_fruits)

first_letter=[i[0] for i in upper_fruits]
print(first_letter)

nums=[i for i in range(1,10)]
print(nums)

nums3= [i for i in range(1,22) if i%3==0]
print(nums3)