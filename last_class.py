# # #list comprehension: 6 eg
# # #lambda: defn, syntax, eg 3, __name__
# # #map
# # #filter
# # #project
# #
# #
# # num=[1,2,3,4]
# # double=[n*2 for n in num]
# # print(double)
# # # double=[]
# # # for n in num:
# # #     n=n*2
# # #     double.append(n)
# # # print(double)
# #
# # even=[n for n in num if n%2==0]
# # print(even)
# #
# # fruits=["apple", "banana", "mango"]
# # fruits_upper=[n.upper() for n in fruits]
# # print(fruits_upper)
# #
# # numbers=[n for n in range(1,11)]
# # print(numbers)
# #
#
# #lambda args: return exp
# # add= lambda x,y: x+y
# # print(add(3,5))
# # print(print.__name__)
#
# # even= lambda x: x%2==0
# # print(even(2))
#
# #map(func(),iterable)
# # list1=[2,4,6,8]
# # list2=list(map(lambda x:x*2,list1))
# # print(list2)
#
# #filter(func(),iterable)
# all_nums=[1,2,3,4,5,6,7]
# even_nums=list(filter(lambda x: x%2==0, all_nums))
# print(even_nums)
