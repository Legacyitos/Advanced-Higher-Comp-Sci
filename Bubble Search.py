array = [2,213,13192,1239123912319,1921812,18121,21]
print("unsorted Array", array)
n = len(array)
for x in range(n):
    swapped = False
    for y in range(n-x-1):
        if array[y] > array[y+1]:
            array[y],array[y+1] = array[y+1],array[y]
            swapped = True
        if not swapped:
            break
print("sorted array", array)
