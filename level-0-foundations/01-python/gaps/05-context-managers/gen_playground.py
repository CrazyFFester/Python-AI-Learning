import inspect


def g():
    print("A")
    try:
        yield 1
    finally:
        print("cleanup")
    print("B")
    yield 2
    print("C")


gen = g()

print(inspect.getgeneratorstate(gen))
print(type(gen))
print(next(gen, None))
print(inspect.getgeneratorstate(gen))
print("----------------")
print(next(gen, None))
print(inspect.getgeneratorstate(gen))
print("----------------")
print(next(gen, None))
print(inspect.getgeneratorstate(gen))
print("----------------")

# gen = g()
# next(gen)
# gen.throw(ValueError("boom"))


gen = g()
next(gen)
gen.close()
