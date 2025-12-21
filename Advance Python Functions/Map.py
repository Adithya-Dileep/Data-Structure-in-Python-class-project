def myfunc(a, b):
    return a + ' ' + b
x = map(myfunc, ('dog', 'cat', 'cherry'), ('barks', 'meows', 'blossom'))
print(x)
print(list(x))