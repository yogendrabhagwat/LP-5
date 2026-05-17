import numpy as np

n=int(input("Enter Number of Matrices: "))

m=[]

for k in range(n):

    r,c=map(int,input(f"\nEnter Rows and Columns of Matrix {k+1}: ").split())

    print(f"Enter Matrix {k+1}:")

    x=[list(map(int,input().split())) for i in range(r)]

    if any(len(i)!=c for i in x):
        print("\nWarning: Number of elements does not match column size")
        exit()

    m.append(np.array(x))

for i in range(n):
    print(f"\nMatrix {i+1}:")
    print(m[i])

r=m[0]

for i in range(1,n):

    if r.shape[1]!=m[i].shape[0]:
        print("\nWarning: Matrix Multiplication Not Possible")
        exit()

    r=np.dot(r,m[i])

print("\nResult:")
print(r)