def check(n):
    for i in range(1, n + 1):
        if i % 2 == 0:
            print(i, "-> Even")
        else:
            print(i, "-> Odd")

n = int(input("Enter n: "))
check(n)