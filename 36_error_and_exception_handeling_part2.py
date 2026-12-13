# Write a program to get the even numbers
# in between a user specified range.

try:
    import time
    bigining = time.perf_counter()

    start = int(input("Enter start of range: "))
    end   = int(input("Enter end of range: "))
    step  = int(input("Enter step of range: "))
    evens = []
    def get_evens(start, end, step):
        for i in range(start, end, step):
            if i % 2 == 0:
                evens.append(i)
        return evens
    
except (NameError, SyntaxError, StopIteration, ValueError) as e:
    print(f"Message: {e}")
else:
    print(get_evens(start, end, step))
finally:
    evens.clear()
    the_end = time.perf_counter()
    total_time_taken = f"{the_end-bigining:.3f}"
    print(f"Program Executed Successfully in {total_time_taken} seconds.")

print(evens)