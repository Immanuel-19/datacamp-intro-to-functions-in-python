def raise_val(n):

    def inner(x):
        raised = x ** n
        return raised
    
    return inner

square = raise_val(2)
squared = square(2)

print(squared)


# Using the keyword "non-local"

def outer():
    n = 1

    def inner():
        nonlocal n
        n = 2
        print(n)

    print(n)
    inner()
    print(n)

outer()


def three_shouts(word1, word2, word3):

    def inner(word):
        return word + '!!!'

    return (inner(word1), inner(word2), inner(word3))

print(three_shouts('a', 'b', 'c'))


def shout_echo(word):
    echo_word = word + word

    print(echo_word)

    def shout():
        nonlocal echo_word
        echo_word = echo_word + '!!!'

    shout()

    print(echo_word)

shout_echo('hello')