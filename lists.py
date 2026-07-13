
''' Creating a list --> '''

list = [1, True, "hi", 2.6, None] 
print("List : ", list)


# accessing elements of list (+ve indexing) -->
print(list[0])
print(list[2])


# accessing elements of list (-ve indexing) -->
print(list[-1])
print(list[-3])



''' Nested list(2d list) --> '''
matrix = [
    [1, 2],
    [3, 5, 7],
    [9, 2, 3]
]

print(matrix[1][1]) # 5



''' List Slicing --> '''

# list - [1, True, "hi", 2.6, None] 

print(list[2:5])
print(list[:5])
print(list[2:])
print(list[:])
print(list[-4:-1])