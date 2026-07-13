
''' List methods --> '''

list = [1, 4, 6, 2, 3]

# .append(ele) -->
list.append(23)
print("apeending 23 : ", list, end="\n\n")

# .insert(idx, ele) -->
list.insert(6, True)
print("inserting True at 6 idx : ", list, end="\n\n")

# .pop(idx) -->
list.pop(2)
print("Popping ele at 2nd index : ", list, end="\n\n")

# .remove(ele) -->
list.remove(23)
print("removing element 23 : ", list, end="\n\n")

# .reverse() -->
list.reverse()
print("Reverse list  : ", list, end="\n\n")

# .sort() -->

# acsending order ->
list.sort()
print("sort in acsending order : ", list, end="\n\n")

# desending order ->
list.sort(reverse=True)
print("sort in desending order : ", list, end="\n\n")