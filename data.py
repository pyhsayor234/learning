#first_name = "Mercy"

#print(f"First Name: {first_name}, Type: {type(first_name)}")

#integar_num = 30
#print(f"Integer Number: {integar_num}, Type: {type(integar_num)}")

#decimal_num = 30.5
#print(f"Decimal Number: {decimal_num}, Type: {type(decimal_num)}")

#linear_num = 1 + 2j
#print(f"Linear Number: {linear_num}, Type: {type(linear_num)}")


#fruits_liked = ["Mango", "strawberry", "papaya", "grapes"] 
#print(f"Fruits Liked: {fruits_liked}, Type: {type(fruits_liked)}")
#fruits_liked.append("banana")
#print(f"fruits_liked: {fruits_liked}")

#fruits_liked[1] = "cherry"
#print(f"fruits_liked: {fruits_liked}")

#fruits_tuples = ("Mango", "strawberry", "papaya", "grapes")
#print(f"Fruits Tuples: {fruits_tuples}, Type: {type(fruits_tuples)}")

#print(f"fruits tuples: {fruits_tuples}")
 

#num_range = range(10)
#print(f"range: {num_range}, type: {type(num_range)}")
#print(f"range (10): {list(num_range)}")

#person = {
   # "name": "Mercy",
  #  "age": 20,
 #   "city": "Lagos"
#} 

#person["email"] = "mercy@example.com"
#person["age"] = 22
#print(f"dictionary: {person}, Type: {type(person)}")

#print(f"person's name: {person['name']}")



#assignment_bag = {
 #   "size": "medium",
  #  "price": 5000,
   # "color": "blue"
#}
#print(f"assignment_bag: {assignment_bag}, Type: {type(assignment_bag)}")

"""
unique_fruits = {"papaya", "avocado", "mango", "papaya"}
unique_fruits.add("strawberry")
print(f"Unique Fruits: {unique_fruits}, Type: {type(unique_fruits)}")

frozen_unique_fruits = frozenset({"papaya", "avocado", "mango", "papaya"})
print(f"Frozen Unique Fruits: {frozen_unique_fruits}, Type: {type(frozen_unique_fruits)}")
"""
"""
is_active = True
has_permission = False
is_greater = 2 > 5
print(f"Is Active: {is_active}, Type: {type(is_active)}")
print(f"Has Permission: {has_permission}, Type: {type(has_permission)}")
print(f"Is 2 > 5? {is_greater}, Type: {type(is_greater)}")
"""
"""
byte_data = b"Hello"
print(f"Bytes: {byte_data}, Type: {type(byte_data)}")
print(f"First byte: {byte_data[0]}", f"Second byte: {byte_data[1]}")


byte_array_data = bytearray(b"World")
byte_array_data[0] = 87 # Change 'W' (ASCII 87) to 'w' (ASCII 119)
byte_array_data[0] = 119
print(f"Bytearray: {byte_array_data}, Type: {type(byte_array_data)}")
"""
"""
user_name = input("please enter your name: ")
age = input("please enter your age: ")
time_of_entry = input("please enter the time of entry: ")
print(f"User Name: {user_name}, Age: {age}, Time of Entry: {time_of_entry}")
"""

#first_number = int(input("Please enter the first number: "))
#second_number = int(input("Please enter the second number: "))
#sum_of_numbers = first_number + second_number
#print(f"The sum of {first_number} and {second_number} is: {sum_of_numbers}")

"""
first_number = int(input("Please enter the first number: "))
second_number = int(input("Please enter the second number: "))
multiplication_of_numbers = first_number * second_number
print(f"The multiplication of {first_number} and {second_number} is: {multiplication_of_numbers}")
"""

"""

single_item_tuple = ("just one",)
not_a_tuple = ("this is just a string")
print(f"A single-item tuple: {single_item_tuple}, type: {type(single_item_tuple)}")
print(f"Not a tuple: {not_a_tuple}, type: {type(not_a_tuple)}")

packed_tuple = 10, 20, "thirty"
print(f"Packed tuple: {packed_tuple}, type: {type(packed_tuple)}")
"""
"""
#dont understand
mutable_tuple = (1, 2, [3, 4, 5])
print(f"Original mutable tuple: {mutable_tuple}")
mutable_tuple[2][0] = 99 # Change an element inside the list
print(f"Tuple after modifying the list inside it: {mutable_tuple}")
"""

"""
numbers = (1, 2, 3, 4, 5, 6)
first, *middle, last = numbers
print(f"First: {first}, Middle: {middle}, Last: {last}")
"""




"""
def merge_sort(arr):
    if len(arr) > 1:
        left_arr = arr[:len(arr)//2]
        right_arr = arr[len(arr)//2:]
        merge_sort(left_arr)
        merge_sort(right_arr)
        i = 0
        j = 0
        k = 0
        while i < len (left_arr) and j < len(right_arr):
            if left_arr[i] < right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1
        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1



arr_test = [2,3,5,1,7,4,4,4,2,6,0]
merge_sort(arr_test)
print("Sorted array:", arr_test)
"""
"""
age = 10
if age > 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")    
"""

"""
name = input("please enter your name:")
if name == "fisayo":
      print(f"my name is {name}")
elif name == "damilare":
    print(f"this is not my name")
else:
    print("wrong name input")


name = input("Name:")
age = int(input("Age: "))
residence = input("Residence: ")
state_of_origin = input("Origin: ") 
if name == "Physayor" and age == 25 and residence == "Ikeja" and state_of_origin == "Ondo":
    print(f"my name is {name}")
elif name == "ayomide" and age == 30 and residence == "Lagos" and state_of_origin == "Ogun":
    print(f"my name is {name}")
else:
    print("information does not match any known person")


amount = "50000"
if amount.isdigit() and int(amount) >60000:
    print("you are eligible for a loan")
elif amount.isdigit() and int(amount) <= 30000:    
        print("you are eligible for a small loan")
else:
    print("you are not eligible for a loan")

age = 18
gender = "male"
if age >= 18 or gender == "female":
    print("you are eligible for the program")

try:
    num_str = "fisayo"
    num = int(num_str)
    print(f"Converted number: {num}")
 except ValueError:
    print(f"Error: Could not convert '{num_str}' to an integer.")
finally:
    print("this block is executed")    

try:
    name = input("please enter your name: ")
    if not name.isalpha():
        raise ValueError("Name must contain only letters.")
    result = 10 / 0    
except ValueError:
    print("Invalid input. Please enter a valid name.")
except NameError:
    print("NameError: 'jamaal' is not defined.")
except Exception as e: 
    print(f"Error occurred: {e}")
else:
    print(f"Processing successful. Result: {Result}")
finally:
    print("Execution finished.")
print()


first_number = int(input("input your number:"))
second_number = int(input("input your second number:"))
try:
    if second_number == 0:
        raise ZeroDivisionError
    else:
        division_result = first_number / second_number
        print(f"The division of {first_number} by {second_number} is: {division_result}")
except ZeroDivisionError:
    print(f"Error: cannot divide by zero.")
finally:
    print("correct input")  

first_number = int(input("input your number:"))
second_number = int(input("input your second number:"))
division_result = first_number / second_number
print(f"The division of {first_number} by {second_number} is: {division_result}")
print("correct input")

day = input("please enter the day of the week: ")
match day:
    case "Monday":
        print("start of the week")
    case "Friday" :
        print("end of the week")
    case "Saturday" | "Sunday":
        print("weekend")
    case _:
        print("Midweek Day")


fruits = ["Mango", "strawberry", "papaya", "grapes"]
for fisayo in fruits:
    print(f"I have a {fisayo}")
print()


#
for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} is even")
    elif i % 3 == 0:
        print(f"{i} is divisible by 3")
    else:
        print(f"{i} is odd")

    if i % 5 == 0:
        print(f"{i} is divisible by 5")

    print("correct input")

in-built functions
strings
lists
tuples
dictionaries 
integar
float 
bool
sets
frozensets
bytes 
bytesarray
memory view
for   in

#for loop

names = ["Mercy", "Damilare", "Ayomide"]
for boy in names:
    print(f"my name is {boy}")


name = "physayor"
for char in name:
    print(char)
#for loop with range
range(7)
num = []
for i in range (7):
    num.append(i + 10)
print(num)

fruits = ["strawberry","mango", "papaya", "grapes","avocado"]
for index, fruit in enumerate(fruits):
    print(f"{fruit}, {index + 1}")

#while loop
count = 0
while count < 3:
    print(f"Count: {count}")
    count += 1

i = 0
while True:
    print(i)
    if i >=2:
       break
    i += 1

for i in range(5):
    if i == 2:
        continue
    print(i)


num_list =[2,8,7,9,10]
for num in num_list:
    if num == 9:
      continue
    print(num)

a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
result = a - b
print(f"subtraction total is: {result}")

a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
result = a * b
print(f"multiplication total is: {result}")

a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
result = a / b
print(f"division total is: {result}")

a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
if a % b == 0:
    print(f"even number")
else:
    print(f"odd number")
result = a % b 

exponent = 10 ** 3
print(f"exponent total is: {exponent}") 

Numbers = [10, 20, 30, 40, 50]
print(f"Numbers: {Numbers}", f"Type: {type(Numbers)}")

Fruit = ("papaya", "grapes","avocado")
print(f"Fruit: {Fruit}", f"Type: {type(Fruit)}")

Person = {"Name": "faruq", "Age":11}
print(f"Person: {Person}", f"Type: {type(Person)}")

Numbers.append(60)
print(f"Updated Numbers: {Numbers}")

is_apple_in_fruit = "apple" in Fruit
print(f"Is 'apple' in Fruit?: {is_apple_in_fruit}")

update_age = 12
Person["Age"] = update_age
print(f"Updated Person: {Person}")


from collections import deque

def bidirectional_bfs(graph, start, goal):
    #checking if start and goal are the same
    if start == goal:
        return 0
 #[start] is the path from start to goal, which is just the start node itself, and 0 is the distance since we are already at the goal.


    front = {start}
    back = {goal}
    visited_front = {start}
    visited_back = {goal}
    dist = 0

    while front and back:
        dist += 1

        # Expand the smaller side of the search to optimize performance. this helps to reduce the number of nodes explored, especially in cases where the search space is large and the start and goal nodes are far apart.
        if len(front) > len(back):
            #if the front set is larger than the back set, we swap them to ensure that we always expand the smaller side. This is done by swapping the front and back sets, as well as their respective visited sets.
            front, back = back, front
            visited_front, visited_back = visited_back, visited_front

        next_front = set()
        for node in front:
            for neighbor in graph[node]:
                if neighbor in visited_back:
                    return dist
                if neighbor not in visited_front:
                    visited_front.add(neighbor)
                    next_front.add(neighbor)

        front = next_front

    return -1




if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    start_node = 'A'
    goal_node = 'F'
    distance = bidirectional_bfs(graph, start_node, goal_node)
    print(f"Shortest distance from {start_node} to {goal_node}: {distance}")

#functions with parameters
 #arguments functions
def greet_me(name, age):
    print(f"Good morning, {name}! Your age is {age} years old.")
greet_me("Mercy", 18)
greet_me("jamaal", 21)

def show_age(age):
    print(f"The users age is {age} years")
show_age(18)
show_age(21)

#return functions
def add_numbers(num1,num2):
    sum = num1 + num2
    return sum
print(add_numbers(5,10))


#default arguements
def multiply_numbers(num1,num2 =4):
    mult = num1*num2
    return mult
print(multiply_numbers(3,6))
print(multiply_numbers(2))
"""
#Arbitrary Arguments
def about_me(name, age, residence, state_of_origin):
    return f"my name is {name}, I am {age} years old,I live at {residence},I hail from {state_of_origin}"
#print(about_me("mercy", 19))
#print(about_me(age=19,name="mercy"))
name = input("Name: ")
age = input("Age: ")
residence = input("Residence: ")
state_of_origin = input("State of Origin: ")

print(about_me(name, age,residence,state_of_origin))
if name == "Physayor" and age == 25 and residence == "Ikeja" and state_of_origin == "Ondo":
    print(f"my name is {name}")
elif name == "ayomide" and age == 30 and residence == "Lagos" and state_of_origin == "Ogun":
    print(f"my name is {name},I am {age} years old,I live at {residence},I hail from {state_of_origin}")
else:
    print("information does not match any known person")


