# ask the user to enter the element
arr = list(map(int,input(" Enter the Elements in linear array element:").split()))
# ask the target element
target = int(input("Enter the Target Elements :"))
#sort the array element
arr.sort()
# linear search logic
def linear_search(arr , target ):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1



print(" Sorted Arrays:" , arr)
print(" Targeted elements is :", target)

# call the function
result = linear_search(arr, target)

#print the results 
if result != -1 :
    print("Element is found at index ", result)
else:
    print("Element is NOT found")