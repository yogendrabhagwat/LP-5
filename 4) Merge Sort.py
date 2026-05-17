from concurrent.futures import ThreadPoolExecutor

n=int(input("Enter Array Size: "))

a=list(map(int,input("Enter Elements: ").split()))

if len(a)!=n:
    print("\nWarning: Number of elements does not match array size")

else:

    def merge(l,r):
        x=[]

        while l and r:
            x.append(l.pop(0) if l[0]<r[0] else r.pop(0))

        return x+l+r

    def msort(a):
        if len(a)<=1:
            return a

        m=len(a)//2

        return merge(msort(a[:m]),msort(a[m:]))

    def pmsort(a):
        if len(a)<=1:
            return a

        m=len(a)//2

        with ThreadPoolExecutor(2) as e:
            l,r=list(e.map(msort,[a[:m],a[m:]]))

        return merge(l,r)

    print("\nSequential Merge Sort:", msort(a))
    print("Parallel Merge Sort  :", pmsort(a))