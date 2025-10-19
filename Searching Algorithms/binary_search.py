def binary(arr, target):
    low =0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high)//2
        if arr[mid] == target:
            return mid 
        elif arr[mid] < target:
            low = mid +1 
        else:        
            high = mid - 1
    return -1 

# ask the user to type array elemets 
arr = list(map( int , input(" enter elements seperated by spaces:").split()))
# ask the user for target element 
target =int ( input(" Enter the target element:"))
#sort the array
arr.sort()

#print the results 
print(" Sorted Arrays :", arr)
print("Target:", target)

result = binary(arr , target)
if result != -1:
    print("Element is found at index", {result})
else:
    print("Element is not Found ")