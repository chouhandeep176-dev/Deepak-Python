''' Creating a string --> '''

#       0123456789
str1 = "hello world!"
print(str1, type(str1), end="\n\n")



''' Accessing characters from strings --> '''

print("First character : ", str1[0])
print("Last character : ", str1[len(str1)-1], end="\n\n")



''' Negative indexing --> '''

print("Last character : ", str1[-1])
print("Second-Last character : ", str1[-2], end="\n\n")



''' String slicing --> '''

# syntax -> string_name[starting_idx : Ending_idx] 

print(str1[1:4])
print(str1[:4])
print(str1[6:])
print(str1[:])
print(str1[-6:-1], end="\n\n")


''' 'Concatenation' and 'multiplication' of strings --> '''

print("Concatenation : ", "hello" + " " + "world")
print("Multiplication : ", "hello "*3)