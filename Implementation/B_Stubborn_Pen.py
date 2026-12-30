t = int(input())



for i in range(t):
    n = int(input())
    letters = input()

    ans = 0


    for i in range(1,len(letters)):
        if letters[i-1] == letters[i]:
            ans+=1

    if letters[0] == "B":
        ans+=1

    print(ans)
    