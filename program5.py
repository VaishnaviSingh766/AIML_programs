
def addition(A, B):
    C = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        C.append(row)
    return C


def subtraction(A, B):
    C = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        C.append(row)
    return C


def transpose(A):
    T = []
    for j in range(len(A[0])):
        row = []
        for i in range(len(A)):
            row.append(A[i][j])
        T.append(row)
    return T


# Input matrices
r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

A = []
B = []

print("Enter elements of first matrix:")
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    A.append(row)

print("Enter elements of second matrix:")
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    B.append(row)

# Display results
print("Matrix Addition:")
for row in addition(A, B):
    print(row)

print("Matrix Subtraction:")
for row in subtraction(A, B):
    print(row)

print("Transpose of first matrix:")
for row in transpose(A):
    print(row)

print("Transpose of second matrix:")
for row in transpose(B):
    print(row)
