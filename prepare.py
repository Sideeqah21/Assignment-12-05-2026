"""
#text = 0123456789
text = "She is a girl "
print(text[7])
print(text[2:7])
print(text[0:11])
print(text[-1: -7: -1])
print(lens(text))
print(type(text))
end = "I love myself"
print(text+end)
"""
"""
name = "Maryam"
age = 15
print(f"My name is {name} and I am {age} years old")

age = int(input("Enter your age  :  "))
if age >= 18:
    print("Adult")
elif age <= 13:
    print("Child")
else :
    print("Teenager")        

text = "Nigeria"
print(text[0])
print(text[0:3])
print(len(text))    
"""
"""
print("hello", end = " ") 
print("how are u doing?")
print("Hello World!", end=" ")
print("I will print on the same line.")
"""

"""
x = str(3)    
y = int(3)    
z = float(3) 
print(x,y,z)
"""

"""
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)
"""

"""
names = ["Maryam", "Sideeqah", "Abiola"]
a , b, c = names
print(b)
"""

"""
x = "Python"
y = "is"
z = "awesome"
print(x, y, z)
"""

"""
a = "She "
b = "is "
c = "a medstudent "
d = "and a programmer "
e = "and a Haafidhah "
print(a, b, c, d, e)
print(a + b + c + d + e)
"""

"""
x = 5  
y = " John"
print(str(x + y)
"""

"""
x = 5
y = "John"
print(x, y)
"""

"""
print('Hello','World')
"""

"""
import random

print(random.randint(1,100))
"""

"""
first = "Maryam"
last = "Muyili"

full = first +" " + last 
print(full)
"""

"""
name = "maryam "  * 3
print(name)
"""

"""
text = "Python is fun and interesting"
print(text.upper())
print(text.lower())
print(text.swapcase())
print(text.capitalize())
print(text.title())
print(text.count("t"))
print(text.find("o"))
print(text.replace("Python","Mathematics"))
print(text.isdigit())
print(text.isalpha())

"""

"""
a = "Hello Maryam"
print("hello" in a)
print("Hello" in a)
"""

"""
names = ["Maryam","Sideeqah","Abike"]
names[1]= "Muyili"
print(names)
names.append("Mabadeje")
print(names)
names.insert(0,"Sideeqah")
print(names)
names.insert(1,"Sideeqah")
print(names)
names.remove("Sideeqah")
print(names)
names.pop()
print(names)
#names = len(names)
#print(names)

for name in names:
    print(name)

print("Abiola" in names)
print(names[2])
print(names[1:4])
print(names[2:])
print(names[:3])
"""

"""
mine= "I'm a girl"
print(mine)
name = "Maryam\nSideeqah"
print(name)
name = "Maryam\tSideeqah"
print(name)
name = "Maryam\\Sideeqah"
print(name)
name = "Maryam\"Sideeqah"
print(name)
name = "Maryam\'Sideeqah"
print(name)
name = 'He said "Python is fun"'
print(name)
name= "Sideeqah/Maryam"
print(name)
"""


#name = "Sideeqah"
#name= """
#Madagascar,
#surrounded by islands,
#Hmm...Am I right?,
#Well I guess I am."""
#print(name)



print("He said \'I'm learning Python\'")
print(r"C:Users\Maryam\Documents")

myself = """
I am Maryam
I want to be a cardiologist who uses tech to make operations faster and also a Haafidhah
My best subject is Biology
"""
"""
print(myself)
text = "Python"
print(text[:-1])
"""
subjects = ["Mathematics","English","Science","Chemistry","Physics"]
print(subjects)
print(len(subjects))
subjects = list(("Mathematics","English","Science","Chemistry","Physics"))
print(subjects) 
subjects.insert(1, "Literature")
print(subjects)
print(len(subjects))
subjects.append("History")
subjects.clear()
subjects.copy()
print(subjects)


