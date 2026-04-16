#data structures:
#list: ordered, mutable, different datatypes
#tuple
#dict
#set

my_list=[1,2,3,4]
#print(type(my_list))
# sub_list=my_list[3:0:-1]
# print(sub_list)

# for i in my_list:
#     print(i)

# my_list[0]= 10
# print(my_list)

# name ="Ram"
# name[0]="S"
# print(name)

# my_list.append("Sam")
# print(my_list)
# my_list.insert(1,"Sam")
# print(my_list)

# my_list.pop(2)
# print(my_list)

# my_list.remove(1)
# print(my_list)

# print(len(my_list))

# char= input("Enter string").lower()
# for i in char:
#     if i in ["a","e","i","o","u"]:
#         char=char.replace(i,"")
# print(char)

# fruits= ["apple","banana","canberry"]
# for i in range(len(fruits)):
#     print(i+1,fruits[i])

# i=0
# while i< len(fruits):
#     print(i+1, fruits[i])
#     i+=1

# for i, fruit in enumerate(fruits, start=1):
#     print(i, fruit)


#for loop with range(len())
#list while loop
#enumerate(), start
#combinig lists
#nested lists

# i=0
# while i<len(fruits):
#     print(i+1,fruits[i])
#     i+=1

fruits= ["apple","banana","canberry"]
# for i in range(len(fruits)): #range(3)
#     print(i+1,fruits[i])
# i=0
# while i<len(fruits):
#     print(i+1,fruits[i])
#     i+=1

#nested list: list within a list
# student=[["Sam","Ram"],[24,23]]
# print(student)

#enumerate:
# for index, value in enumerate(fruits):
#     print(index, value)

# print(enumerate(fruits))

list_1=["a","b"]
list_2=["c","d"]
list_3= list_1+list_2
print(list_3)