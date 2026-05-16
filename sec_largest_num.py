n = list(map(int,input("Enter list of number with spaces : ").split()))
m = n.sort()
l = -1
if n[0] == n[1]:
    print( l , "(second distinct element.)")
else:
    print("The Second largest number is ",n[-2])
