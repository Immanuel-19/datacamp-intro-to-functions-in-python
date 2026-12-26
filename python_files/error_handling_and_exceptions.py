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

# print(sqrt(-2))


def shout_echo(word1, echo=1):

    echo_word = ''
    shout_word = ''

    try:
        echo_word = word1 * echo
        shout_word = echo_word + '!!!'
    except:
        print('word1 must be a string and echo must be an integer.')

    return shout_word

print(shout_echo('particle', 'accelerator'))


def shout_echo2(word1, echo=1):

    echo_word = ''
    shout_word = ''

    try:
        if echo < 0:
            raise ValueError('echo must be greater than or equal to 0')
        echo_word = word1 * echo
        shout_word = echo_word + '!!!'
    except TypeError:
        print('word1 must be a string and echo must be an integer.')

    return shout_word

print(shout_echo2('particle', 3))