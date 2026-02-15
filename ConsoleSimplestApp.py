#Data Types
#string
name = input("Enter your name. Example: Maxat : ")
#int
age = int(input("Enter your age. Example: 25 : "))
#float
height = float(input("Enter your height. Example: 1.75 : "))
#boolean     camelCase snake_case PascalCase
user_input = input("Enter *True* if you are male and *False* if you are not. : ").strip().lower()
isMale = user_input == 'true'
#array (list)
friends = input("Enter your friends' names separated by commas (e.g., Sasha,Masha) : ").split(',')
friends = [n.strip() for n in friends]

# Functions
def introduce(name,age,height,isMale,friends):
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Height: {height}")
    print(f"Is Male: {isMale}")
    # for loop
    for n, f in enumerate(friends, start=1):
        print(f"{n} - friend's name is: {f}")

#Call function
introduce(name,age,height,isMale,friends)
