t = int(input())


for i in range(t):
    a,b,c = map(int,input().split())

    x = [a,b,c]

    best = sorted(x)

   
    if best[0] == best[1] - 1 and best[1] == best[2] -1:
        print("YES")
    else:
        print("NO")




