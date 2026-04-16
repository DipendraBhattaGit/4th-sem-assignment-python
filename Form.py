name= input("Name:")
age=input("Age:")
height=float(input("Height:"))
country=input("Country:")
print(f"""Hello {name.upper()}
You are {age} years old.
Your height is {height:.2f}.
Your country is {country.capitalize().}
Your nickname is {name[0:2]+name[-2:].}
""")