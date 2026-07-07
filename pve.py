
numbers = {
    1 : "one",
    2 : "two",
    3 : "three",
    4 : "four",
    5 : "five",
    6 : "six",
    7 : "seven",
    8 : "eight",
    9 : "nine",
    10 : "ten"
}
amount = 0
max_amount = 5
while amount < 5:
    request = int(input("enter a digit to change it to words  ; "))
    if request in numbers:
        print(numbers[request])
        amount += 1
    else:
        print("invalid input")

while amount == max_amount:
    print("Program ended")
    break



#request = numbers.keys
#request = numbers.get("request", "not there")
#print(request)

