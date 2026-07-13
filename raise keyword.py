
# Raising inbult error -->

list = [3, 2, 5, 8]
index = int(input("Enter a index : "))

if(index < 0):
    raise IndexError("-ve index are restricted ")

print(f"Value at index {index} is : {list[index]} ")
