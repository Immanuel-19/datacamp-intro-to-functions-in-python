echo_word = lambda word1, echo: word1 * echo

result = echo_word('Immanuel', 5)

print(result)


# map() and lambda functions

spells = ["protego", "accio", "expecto patronum", "legilimens"]

shout_spells = map(lambda item: item + '!!!', spells)

print(list(shout_spells))


# filter() and lambda functions

fellowship = ['frodo', 'samwise', 'merry', 'pippin', 'aragorn', 'boromir', 'legolas', 'gimli', 'gandalf']

result = filter(lambda member: len(member) > 6, fellowship)

print(list(result))


# reduce() and lambda functions

from functools import reduce

stark = ['robb', 'sansa', 'arya', 'brandon', 'rickon']

result = reduce(lambda item1, item2: item1 + item2, stark)

print(result)