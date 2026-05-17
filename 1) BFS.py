from concurrent.futures import ThreadPoolExecutor

t={}
n=int(input("Enter Number of Nodes: "))

print("Enter Edges:")

for _ in range(n-1):
    u,v=map(int,input().split())
    t.setdefault(u,[]).append(v)
    t.setdefault(v,[]).append(u)

s=int(input("Enter Starting Node: "))

v=[s]
l=[s]

print("Parallel Breadth First Search Traversal:",end=" ")

with ThreadPoolExecutor(2) as e:
    while l:
        print(*l,end=" ")

        l=[y for k in e.map(lambda x:t[x],l)
           for y in k if y not in v and not v.append(y)]