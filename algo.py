array = [1,2,21,23,91,999]
mini  = 0
maxa = len(array) - 1
found = False
target = int(input("Input a number you wish to find "))
while found == False and mini<=maxa:
    mid = (mini+maxa)//2
    if array[mid] == target:
        found = True
    elif array[mid] < target:
        mini = mid +1
    else:
        maxa= mid -1

if found == True:
    print("found at index", mid)
else:
    print("not found")
