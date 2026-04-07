#r = open("mercy.txt", "r")
#print(r.read())
#r.close()


#try:
 #   with open('mercy.txt', 'w') as mercy:
  #      mercy.write("bhhgfury8yurh\n")
   #     mercy.write("hyfgygfunkrj\n")
    #    mercy.write("gdygygyyy7yt75y\n")
    #print("File written successfully.")
#except IOError as e:
 #   print(f"Error writing to file: {e}")

#w = open("mercy.txt","r")
#print(w.readlines())



#def linear_search(arr, target):
    # Iterate through the array
    #for i in range(len(arr)):
        # If the element is found, return its index
       # if arr[i] == target:
          #  return i
    # If the element is not found, return -1
   # return -1

#my_list = [4, 8, 15, 16, 23, 42]
#target_val = 10
#result = linear_search(my_list, target_val)

#if result != -1:
    #print(f"Element found at index: {result}")
#else:
    #print("Element not found in the list.")
# Output: Element found at index: 2


#def bubble_sort(arr):
 #   n = len(arr)
#    for i in range(n):
 #       for j in range(0, n-i-1):
  #          if arr[j] > arr[j+1]:
  #              arr[j], arr[j+1] = arr[j+1], arr[j]
   # return arr

#my_list = [64, 34, 25, 12, 22, 11, 90]
#sorted_list = bubble_sort(my_list)
#print("Sorted list:", sorted_list)


#def insertion_sort(arr):
 #   for i in range(1, len(arr)):
  #      key = arr[i]
       # j = i - 1
        #while j >= 0 and key < arr[j]:
            #arr[j + 1] = arr[j]
            #j -= 1
        #arr[j + 1] = key
    #return arr
#my_list = [12, 11, 13, 5, 6]
#insertion_sort(my_list)
#print("Sorted list:", my_list)
"""

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

my_list = [64, 25, 12, 22, 11]
sorted_list = selection_sort(my_list)
print("Sorted list:", sorted_list)
"""




about_me ={
    "name" : "jerry jax",
    "age" : 29, 
    "city" : "united kingdom"
}



print (f"person's name:{about_me["name"]}")
print (f"person's age :{about_me["age"]}")
print(about_me)

about_me["email"]="jerryj044@gmail.com"
print (about_me)
about_me["age"]=29,
print (about_me)
unique_fruit = {"apple","grape","orange","apple"}
print(f"set: {unique_fruit}, Type: {type(unique_fruit)}")
unique_names=frozenset({"jax" , "max" , "pomni", "jax"})
print(unique_names)

is_active = True
has_permission = False 
is_greater = 10 > 5 
print(f"is active: {is_active}, type: {type(is_active)}")
print(f"has permission:{has_permission}, type:{type(has_permission)}")
print(f"is 10 > 5? {is_greater}, type: {type(is_greater)}")
