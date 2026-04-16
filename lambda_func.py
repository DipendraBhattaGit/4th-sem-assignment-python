# #small,nameless function in one line
# add = lambda x,y: x+y
# print(add(3,5))
# print(add.__name__)
#
# square= lambda x: x*x
# print(square(5))
#
# is_even= lambda x:x%2==0
# print(is_even(5))


#map : take this func and apply it to each item of the iterable
list1=[1,2,3,4]
list2=list(map(lambda x:x*2, list1))
print(list2)

#filter": goes through each item of an iterable, applies the func, keeps the item where return is true
nums=[4,6,7,9,2,1]
even=list(filter(lambda x:x%2==0, nums))
print(even)



