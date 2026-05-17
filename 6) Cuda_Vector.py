from numba import cuda
import numpy as np

n=int(input("Enter Vector Size: "))

a=np.array(list(map(int,input("Enter Vector A elements: ").split())),dtype=np.int32)
b=np.array(list(map(int,input("Enter Vector B elements: ").split())),dtype=np.int32)

if len(a)!=n or len(b)!=n:
    print("\nWarning: Vector size does not match")

else:

    c=np.zeros(n,dtype=np.int32)

    @cuda.jit
    def add(a,b,c):
        i=cuda.grid(1)

        if i<n:
            c[i]=a[i]+b[i]

    add[1,n](a,b,c)

    print("\nVector Addition Result:",c)