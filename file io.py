import os

''' file input output ''' 

# overwrite data of file -->
file = open("demo.txt", "w")
file.write("new conetent added\n")
file.close()

# read from file -->
file = open("demo.txt", "r")
data = file.read()
print(data)
file.close()

# append data in file -->
file = open("demo.txt", "a")
file.write("item 1\n")
file.write("item 2\n")
file.write("item 3\n")
file.close()


# write data from the beginning -->
file = open("demo.txt", "r+")
file.write("abc conetent added\n")
file.close()

# "with" keyword -->
with open("demo.txt", "r") as f:
    print(f.read())

# remove file -->
os.remove("demo.txt")