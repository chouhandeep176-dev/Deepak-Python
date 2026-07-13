
# WAF to find the length of the list -->

def size(list):
    
    count = 0
    
    for items in list:
        count += 1
        
    return count

list = [2, 5, 1, 8, 10]
print("list :", list)
print("Size of list :",size(list))
