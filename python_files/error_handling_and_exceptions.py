def sqrt(x):
    result = x ** (0.5)
    return result

print(sqrt(4))


# using try/except to catch errors due to user input

def sqrt(x):

    try:
        result = x ** (0.5)
        return result
    except TypeError:
        print('x must be an int or float')

print(sqrt('hi'))


# using 'raise' to raise an error 

def sqrt(x):
    if x < 0:
        raise ValueError('x must be non-negative')
    try:
        return x ** (0.5)
    except:
        print('x must be an int or float')

print(sqrt(-2))