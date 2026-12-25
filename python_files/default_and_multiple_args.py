def add_all(*args):
    sum_all = 0

    for i in args:
        sum_all += i

    return sum_all

print(add_all(2, 4, 5, 6))


def print_all(**kwargs):
    for key, value in kwargs.items():
        print(f'{key}: {value}')

print_all(name='Harry Potter', author='J.K Rowlings')
