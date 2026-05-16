n = list(map(int,input("Enter list : ").split()))
m = n.sort()
l = -1
if n[0] == n[1]:
    print( l , "(second distinct element.)")
else:
    print(n[-2])
