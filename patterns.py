n=4
for i in range(n):
    for j in range(n):
        print("*",end=" ")
    print()

a=6
for i in range(a):
    for j in range(i):
        print("*",end=" ")
    print()

d=6
for i in range(1,d):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


e=6
for i in range(e):
    for j in range(i):
        print(i,end=" ")
    print()


b=6
for i in range(b):
    for j in range(i):
        print(chr(65+j),end=" ")
    print()

c=5
for i in range(c,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()




f=5
for i in range(f,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

g = 5
num = 1

for i in range(1, g + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

h = 5

for i in range(1, h + 1):
    
    for j in range(h - i):
        print(" ", end="")

    for j in range(i):
        print("*", end=" ")

    print()

k = 5

for i in range(1, k + 1):
    for j in range(k - i):
        print(" ", end="")

    for j in range(2 * i - 1):
        print("*", end="")

    print()