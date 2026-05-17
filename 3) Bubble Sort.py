from concurrent.futures import ThreadPoolExecutor

n=int(input("Enter Array Size: "))

a=list(map(int,input("Enter Elements: ").split()))

if len(a)!=n:
    print("\nWarning: Number of elements does not match array size")

else:

    def bubble(a):
        a=a.copy()

        for i in range(len(a)):
            for j in range(len(a)-1):
                if a[j]>a[j+1]:
                    a[j],a[j+1]=a[j+1],a[j]

        return a

    def pbubble(a):
        a=a.copy()

        def c(j):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]

        for i in range(len(a)):
            with ThreadPoolExecutor(2) as e:
                e.map(c,range(len(a)-1))

        return a

    print("\nSequential Bubble Sort:", bubble(a))
    print("Parallel Bubble Sort  :", pbubble(a))