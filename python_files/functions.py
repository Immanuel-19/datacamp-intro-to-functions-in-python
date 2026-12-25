def square(value): # function header
    """ Returns the square of a value"""
    new_value = value ** 2
    return new_value

num = square(4)

print(num)


def shout(word):
    shout_word = word + '!!!'
    return shout_word

yell = shout('congratulations')

print(yell)


def raise_both(value1, value2):

    new_value1 = value1 ** value2
    new_value2 = value2 ** value1

    result = (new_value1, new_value2)

    return result

result = raise_both(2, 3)

print(result)