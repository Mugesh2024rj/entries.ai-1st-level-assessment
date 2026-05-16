n = list(map(int, input("Enter list : ").split()))
m = int(input("target : "))
list = []
for i in range(len(n)):
    for j in range(i+1,len(n)):
        if n[i] + n[j] == m:
            print("[", n[i],", ",n[j] ,"]")

 