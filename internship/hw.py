#Create a list of 5 numbers and print it.

#Use this function to the list append, insert, remove, pop, length
nums = [10, 15, 20, 25, 30]
print("Original list:", nums)

# append
nums.append(35)
print("After append:", nums)

# insert
nums.insert(2, 12)
print("After insert:", nums)

# remove
nums.remove(15)
print("After remove:", nums)

# pop
nums.pop()
print("After pop:", nums)

# length
print("Length:", len(nums))




#Print only Even numbers from the list
nums = [10, 15, 20, 25, 30]

print("Even numbers:")
for i in nums:
    if i % 2 == 0:
        print(i)




#Create a tuple with ten elements and change the 3rd value of the tuple
t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# convert to list
l = list(t)

# change 3rd element (index 2)
l[2] = 100

# convert back to tuple
t = tuple(l)

print(t)





#Find the square of a numbr using function 
def square(n):
    return n * n

print("Square:", square(5))





#Function to display student details name age course using keyworda
def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details(name="Shiya", age=18, course="BCA")