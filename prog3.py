def merge_lists(list1, list2):
    result = []

    for i in list1 + list2:
        if i not in result:
            result.append(i)

    return result


a = []
b = []

n = int(input("How many elements in first list? "))
for i in range(n):
    a.append(int(input("Enter element: ")))

m = int(input("How many elements in second list? "))
for i in range(m):
    b.append(int(input("Enter element: ")))

print("Merged list:", merge_lists(a, b))