def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            print("Element found at position", i + 1)
            return

    print("Element not found")


n = int(input("Enter number of elements: "))
arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

key = int(input("Enter element to search: "))

linear_search(arr, key)