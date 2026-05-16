n = input()
m = n.split()
count = 0
for i in range(0,len(m) + 1):
    for j in range(1,len(m)+1):
        if m[i] == m[j]:
            count += 1
print (count)

