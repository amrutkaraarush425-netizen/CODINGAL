def linear_search(items, target):

    checks = 0
    for i in range(len(items)):
        checks = checks + 1
        if items[i] == target:
            return i, checks
    return -1, checks

def reports(checks, low, mid, high, values):
    print("check", checks, ": low =", mid, "high =", high, " value =", values)


def binary_search(items, target, show=False):
     low =  0
     high = len(items) - 1
     checks = 0
     while low <= high:
         mid = (low + high) // 2
         checks = checks + 1
         if show:
             reports(checks, low, mid, high, items[mid])
         if items[mid] == target:
             return mid, checks
         elif items[mid] < target:
             low = mid + 1
         else:
             high = low - 1
     return -1, checks


scores = [1, 3, 5, 7 , 9, 11, 13, 15, 17]
print("sorted list:", scores, " n =", len(scores))
present = int(input("search for a number that IS in the list:" ))
absent = int(input("search for a number that is NOT in the list:"))
for target in [present, absent]:
    print()
    print(" binary_search for", target)
    index, checks = binary_search(scores, target, True)
    if index == -1:
        print(f"Result: {target} is not in the list({checks} checks)" )
    else:
        print(f"Result: {target} found at index {index} ({checks} checks)")

print()
print("target | linear checks | binary checks")
for target in [1, 9, 17, 4]:
    print(f"{ target : >6} | {linear_search(scores, target)[1]:>13} | {binary_search(scores, target)[1]:>}")

print()
print("Worst case: search for a number bigger than any item")
for n in [9, 100, 1000, 1000000]:
    items = list(range(n))
    checks = binary_search(items, n)[1]
    print(f"n = {n:>9,}  binary search checks = {checks}")                   
            
