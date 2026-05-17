from concurrent.futures import ThreadPoolExecutor

t={}
n=int(input("Enter Number of Nodes: "))

print("\nEnter Edges:")

for _ in range(n-1):
    u,v=map(int,input().split())
    t.setdefault(u,[]).append(v)
    t.setdefault(v,[]).append(u)

s=int(input("\nEnter Starting Node: "))

def f(x,p):
    r=[x]

    for y in t[x]:
        if y!=p:
            r+=f(y,x)

    return r

print("\nParallel Depth First Search Traversal:",end=" ")

print(s,end=" ")

with ThreadPoolExecutor(2) as e:
    for r in e.map(lambda x:f(x,s),t[s]):
        print(*r,end=" ")