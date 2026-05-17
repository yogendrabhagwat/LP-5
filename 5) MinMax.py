import threading,time

def f(a,r,i):
    r[i]=(min(a),max(a),sum(a))

n=int(input("Enter Array Size: "))
a=list(map(int,input("Enter Elements: ").split()))

if len(a)!=n:
    print("\nWarning: Number of elements does not match array size")

else:

    m=len(a)//2
    r=[0,0]

    t=time.perf_counter()

    t1=threading.Thread(target=f,args=(a[:m],r,0))
    t2=threading.Thread(target=f,args=(a[m:],r,1))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("\nMinimum Element :",min(r[0][0],r[1][0]))
    print("Maximum Element :",max(r[0][1],r[1][1]))
    print("Sum of Elements :",r[0][2]+r[1][2])
    print("Average          :",(r[0][2]+r[1][2])/len(a))
    print("Execution Time   :",time.perf_counter()-t)