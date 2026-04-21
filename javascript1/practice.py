list = []

while True:
    n = int(input())
    if n == -1:
        break
    list.append(n)

print(*list[-3:])
