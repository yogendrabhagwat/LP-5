from numba import cuda
import numpy as np

n=int(input("Size: "))

a=np.array([list(map(int,input().split())) for i in range(n)])
b=np.array([list(map(int,input().split())) for i in range(n)])

c=np.zeros((n,n),int)

@cuda.jit
def m(a,b,c):
    i,j=cuda.grid(2)

    if i<n and j<n:
        for k in range(n):
            c[i][j]+=a[i][k]*b[k][j]

m[(1,1),(n,n)](a,b,c)

print(c)