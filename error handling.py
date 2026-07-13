
# Error handling -->

list = [0, 1, 2]

try:
    
    index_1 = int(input("Enter a index : "))
    index_2 = int(input("Enter a index : "))
    
    # raise MemoryError("Memory is full")
    
    print(f"DIvision is {list[index_1] / list[index_2]}")
    
except ZeroDivisionError:
    print("Can not divide by zero !!!")
except ValueError: 
    print("Entered value is not an index !!!")
except IndexError: 
    print("Index is out of bound !!!")
except:
    print("Some other error occured !!!")
    
else:
    print("Division successful")

finally:
    print("Execution of program susccessful")