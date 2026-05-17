from mpi4py import MPI

def q(a):
    return a if len(a)<=1 else q([x for x in a[1:] if x<=a[0]])+[a[0]]+q([x for x in a[1:] if x>a[0]])

c=MPI.COMM_WORLD
r=c.Get_rank()
s=c.Get_size()

if r==0:

    n=int(input("Enter Array Size: "))
    a=list(map(int,input("Enter Elements: ").split()))

    if len(a)!=n:
        print("\nWarning: Number of elements does not match array size")
        exit()

    ch=[a[i::s] for i in range(s)]

else:
    ch=None

x=c.scatter(ch,root=0)

z=c.gather(q(x),root=0)

if r==0:
    print("\nSorted Array:",q([i for j in z for i in j]))























# 1. Download and Install Microsoft MPI:
# https://learn.microsoft.com/en-us/message-passing-interface/microsoft-mpi

# 2. Save file as mpi_Quick.py

# 3. Open Microsoft VS Code

# 4. Open Terminal

# 5. Install mpi4py:
# pip install mpi4py

# 6. Go to file location using cd command

# 7. Run command:
# mpiexec -n 4 python mpi_Quick.py