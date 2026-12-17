def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            print("Element found at position", mid + 1)
            return
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    print("Element not found")


n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)



key = int(input("Enter element to search: "))

binary_search(arr, key)
