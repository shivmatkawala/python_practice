# Range:
    # Range is a sequence of numbers
    # This sequence is immutable
    # Range never stores data in memory
    # sequence of number will be generated on runtime.
    # range initialized using range()

# -----------------------
# Raneg Initialization:
    # start: stop: step [direction]

r1 = range(5)   # default start= 0, stop=5, default step=1, direction => left to right
# print(r1, print(type(r1)))
# print(list(r1))  #[0, 1, 2, 3, 4]

# r2 = range(15, 28)
# print(tuple(r2))

# r3 = range(10, 100, 5)
# print(list(r3))

# r4 = range(50, 20, -3)
# print(tuple(r4))

# print(r4.index(38))
# print(r4.count(29))
# print(r4.start)
# print(r4.stop)
# print(r4.step)