new_value = 10 # global scope

def values():
    new_value = 5 # reassigning here doesn't change the variable's value in the global scope 
    print(new_value)

values() # 5
print(new_value) # 10


new_value2 = 20

def values2():
    global new_value2 # the global keyword help us to access and alter the value of the global variable 
    new_value2 = new_value2 ** 2 # reassigning here changes the variable's value in the global scope 

    print(new_value2)

print(new_value2)

values2()

print(new_value2) # 400. the value changes after the function execution