array = [2,213,13192,1239123912319,1921812,18121,21]
for  x in range(len(array)):
    key = array[x]
    j = x -1

    while j >= 0 and array[j] > key:
        array[j+1] = array[j]
        j = j-1
        
    array[j+1] = key

print(array)
