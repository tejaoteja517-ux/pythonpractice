name=input(  "enter your name:")
print("Hello, " + name + "!")
age=int(input("enter your age:"))
print(name +"" +" You are " + str(age) + " years old.")
if age == 18:
    print("You are now eligible to vote.")
elif age < 18:
    print("You are not eligible to vote.")
else:
    print("You are eligible to vote.")