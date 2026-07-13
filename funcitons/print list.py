
# print elements of a list -->

def printList(list):
    
    length = len(list)
    
    print("Printing the list : ")
    
    idx = 0
    for items in list :
        
        if(idx == length-1):
            print(items, end="")
        else:
            print(items, end=", ")
            idx += 1

list = [2, 5, 1, 8, 10]
print("list :", list)
printList(list)
