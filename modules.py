"""
import random

my_list = [1, 2, 3, 4, 5]
random.shuffle(my_list)
print(*my_list)

print(random.randint(1,60))

"""

"""
x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(x / y)
print(x % y)
print(x ** y)
print(x // y)
"""
"""
x = 10
y = 5

print(x // y)
print(x / y)
"""
"""
x = 24

print(not(x > 0 and x < 10))
"""
"""
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)
print(x is not y)
x = [1, 2, 3]
y = [1, 2, 3]

print(x == y)
print(x is y)
"""
"""
fruits = ["apple", "banana", "cherry"]

print("banana" not in fruits)
print("pineapple" not in fruits)
"""
"""
name = "Sideeqah Maryam"
print("S" in name)
print("M" in name)
print(" " in name)
print("u" in name)
print(name[0:8])
print(name[8:17])
print(name[9:17])
print("abike" in name)
print("abike" not in name)
"""
"""
thislist = list(("apple ,", "banana ,", "cherry ,"))
print(*thislist)
"""
"""
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])
"""
"""
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
"""
"""
fruits = ["apple", "banana", "cherry", "kiwi", "mango","avocado"]
newlist = []

for x in fruits:
  if "a" in x[1]:
    newlist.append(x)

print(newlist)
"""
"""
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)
"""
"""
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)
"""
"""
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

for x in list2:
  list1.append(x)

print(list1)
"""
"""
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list1.extend(list2)
print(list1)
"""
"""
thistuple = ("apple",)
print(type(thistuple))

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))
"""
"""
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[-4:-1])
if "avocado" in thistuple:
  print("Yes, 'avocado' is in the fruits tuple")
else:
  print("Nah that's wrong")"""

"""
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, *yellow, red) = fruits

print(green)
print(yellow)
print(red)"""
"""
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)
thisset = {"apple", "banana", "cherry", True, 1, 2,"False",0}

print(thisset)
"""

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))


student = {
    "name": "Maryam",
    "age":15,
    "school": "MinbarMinds"
}

print(student.items())
print(list(student.items()))
student["age"]= 12
print(student)
student["gender"]= "female"
print(student["gender"])
student["age"] += 2
print(student["age"])

