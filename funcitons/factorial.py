
# find factorial of a number "n"

def fact(n):
    
    curr = 1
    
    for val in range(1, n+1):
        curr *= val
        
    return curr

n = 3
print(f"factorial of {n} is {fact(n)}")


