# this is a comment
# they are notes for you as a programmer
# comments are ignored by Python
print("Hello,World!")# this line prints a message to the screen
name = " Lizbeth " # storing a string in a variable
# string variables are normally enclosed in quotes
age = 16 # storing an integer in a variable
# integers are whole numbers without decimal points
height = 5.7 #storing a float in a variable
#floats are numbers with decimal points
is_student = True #storing a boolean in a variable 
#booleans represent True or False values
#priniting the variables
print("Name", name)
print("Age", age)
print("Height", height)
print ("Is Student:", is_student)
#concatenating strings is what we do to join
#variables together for display
#its represented by the + symbol
print("Hello, my name is" + name + ",I am " + str(age) + " years old, my height is " + str(height) + " feet, and it is " + str(is_student))
#f string are another way to format strings
print(f"Hello, my name is {name}, I am {age} years old, my height is {height} feet, and it is {is_student}")
#create five more variables of different types
home = "Chicago"
favorite_num = 18 
only_child = False
num_friends = 8
breakfest= "pancakes"
print(f"I live in {home}, my favorite number is {favorite_num} and I am an only child:{only_child}. I have {num_friends} friends, and I ate {breakfest} this morning.")