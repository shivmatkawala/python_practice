# Set:
    # Set is a collection.
    # Set is mutable
    # Set is partially heterogeneous
    # Set is is initialized using {}, set()
    # set is unordered
    # Set doesnt support Indexing.
    # Set Doesnt allow duplicates
    # Set allows only immutable elments in it.

#------------------------------------------------------------
# Set Initailization:

# s1 = {9}
# print(s1, type(s1))

# s2 = {11, 3.5, 8+9j, True, "Hello", (1, 2, 3)}
# print(s2, type(s2))

# s3 = {1, 2.2, [1, 2, 3]}
# print(s3, type(s3))   # TypeError: unhashable type: 'list'

# s4 = {"D", 'x', "@", 12, {1, 2, 3}}
# print(s4, type(s4))     # TypeError: unhashable type: 'set'

# s5 = {1, 2, 3, 2, 1, 4, 5, 6, 2, 6}
# print(s5, type(s5))   # {1, 2, 3, 4, 5, 6}
# # NOTE: Automatically python removes elments which are dumpicates, but mainains first occurance them 

# s6 = set()
# print(s6, type(s6))

# s7 = set([1, 2, 3, 4, 2, 1, 4])
# print(s7, type(s7))

# s8 = {True, 12, 90, False, 0, "Hello", 5.5}
# print(s8)

# ----------------------------------------------------

# Set Operation:
    # Union   # Combining 2 sets together and forming new set
    # Difference
    # Intersection

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

# s3 = s1.union(s2)   #{1, 2, 3, 4, 5, 6}
# s3 = s1 | s2
# print(s3)


# s4 = s1.difference(s2)
# print(s4)  # {1, 2}

# s5 = s2.difference(s1)
# print(s5)  # {5, 6

# s6 = s1 - s2
# s7 = s2 - s1
# print(s6)
# print(s7)


# s8 = s1 & s2
# s8 = s1.intersection(s2)
# print(s8)   # {3, 4}

#----------------------------------------------------------

# Built in Methods of Set:
    # Insertion methods:
        # .add()  
        # .update()

# s1 = {1, 2, 3}
# s1.add(5)

# s1.update([6, 7, 8, 9])
# s1.update({11, 22, 33})
# s1.update("WOWW")

# print(s1)


    # Deletion Methods:
        # pop()  # Removes random elment
s1 = {100, 2, 3, 4, 5, 6, 7, 8, 9}
# s1.pop()
# print(s1)

        # discard()
# s1.discard(18)  
# print(s1)

        # remove()
# s1.remove(8)
# s1.remove(18)   # KeyError: 18
# print(s1)

        # clear()
# s1.clear()
# print(s1)

    # update methods:

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}
# 1, 2, 3, 4, 5, 6

# union upadate
# s1.update(s2)
# print(s1)

# difference update
# 1, 2
# s1.difference_update(s2)
# print(s1)  # {1, 2}

# intersection update 
# s1.intersection_update(s2)
# print(s1)   # {3, 4}

    # symmetric difference:
# s3 = s1.symmetric_difference(s2)
# print(s3)

    # symmetric difference update
# s1.symmetric_difference_update(s2)
# print(s1)

    # isdisjoint
# print(s1.isdisjoint(s2))
# print({1, 2, 3}.isdisjoint({8, 9, 0}))


    # issuperset()
    # issubset()

# s1 = {1, 2, 3, 4, 5, 6}   # superset of s2
# s2 = {2, 6}  # subset of s1

# print(s1.issubset(s2))
# print(s1.issuperset(s2))

# print(s2.issubset(s1))
# print(s2.issuperset(s1))
