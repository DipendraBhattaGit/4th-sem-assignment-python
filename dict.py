#defn: KEy-value pair, key must be unique and immutable
#creating dict
# my_dict={
#     "name":"simran",
#     "age":12,
#     "address":"tinkune"
# }
# print(type(my_dict))
# #
# # #accessing values
# print(my_dict["address"])
# #
# # #manipulating values:
# my_dict["name"]="Ramesh"
# print(my_dict)
# #
# # adding:
# my_dict["country"]="Nepal"
# print(my_dict)
# #
# # #removing: pop(), del(), clear()
# my_dict.pop("name")
# print(my_dict)
# #
# del my_dict["age"]
# print(my_dict)
# #
# my_dict.clear()
# print(my_dict)
# print("length of dict:",len(my_dict))
# #
# # #methods= keys(), value(), item()
# #
# #nested dict:
# nested_dict= {
#     "student1":{"name":"ram","age":17},
#     "student2":{"name":"ram","age":17}
#     }
# print(nested_dict)
#
# looping:
students={"name":"Ram", "age":32, "country":"Nepal"}
for v in students.keys():
    print(v)



# my_dict={"name":"Simran", "age":33, "name":"ram"}#key value pair
# # print(my_dict)
#
# print(my_dict.items())