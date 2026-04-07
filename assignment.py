#assignment1
"""
students = {
    "name": "Jane Doe",
    "age": 28,
    "scores": { 85, 90, 88}
}
print(f"Student: {students}, Type: {type(students)}")

average_score = sum(students["scores"]) / len(students["scores"])
students["average_score"] = average_score
print(f"Updated Student: {students}")

students["scores"] = tuple(students["scores"])
print(f"converted Scores: {students['scores']}, Type: {type(students['scores'])}")

#assignment2

numbers = [10, 20, 20, 30, 40, 10, 50]
print(f"List: {numbers}")

unique_numbers = set(numbers)
print(f"duplicate removed: {unique_numbers}, Type: {type(unique_numbers)}")

frozen_numbers = frozenset(unique_numbers)
print(f"Frozen Unique Numbers: {frozen_numbers}, Type: {type(frozen_numbers)}")

even_numbers = [num for num in range(1, 10) if num % 2 == 0]
print(f"Even Numbers: {even_numbers}, Type: {type(even_numbers)}")

exist = 50 in numbers
print(f"Does 50 exist in the list? {exist}, Type: {type(exist)}")

#assignment1
a = int(input("Please enter a number:"))
b = int(input("Please enter a number:"))

sum_result = a + b
print(f"The sum of {a} and {b} is: {sum_result}")

product_result = a * b
print(f"The product of {a} and {b} is: {product_result}")

remainder_result = a % b
print(f"The remainder of {a} divided by {b} is: {remainder_result}")

a_greater_than = a > b
print(f"is a greater than b:{a_greater_than}")

both_conditions = (a > 10) and (b < 10)
print(f"Both conditions: {both_conditions}")

#assignment2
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
"""
class MySet:
    def __init__(self):#this should initialize an empty list to store the unique values of the set
        self.data = [] 
    def add(self, value):
      if value not in self.data:
        # what should go here?
         def remove(self, value):
          if value in self.data: #prevents duplicates and only adds unique values to the set
            self.data.remove(value) #removes value from the set if it exists
         def contains(self, value): 
             return value in self.data #returns true if value is in the set, false otherwise
nums = [1, 2, 2, 3, 4, 4]#this should create a list of numbers with duplicates
test_set = MySet()#this should create an instance of MySet
for num in nums:#this should iterate through the list of numbers and add them to the set
    test_set.add(num)#this should add 1, 2, 3, and 4 to the set, but not duplicates
print(test_set.data)  # Should print [1, 2, 3, 4]



























