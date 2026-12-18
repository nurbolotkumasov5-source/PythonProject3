n = int(input())
zero = 0
positive = 0
negetive = 0
for i in range(1, n+1):
    number = int(input())
    if number == 0:
        zero += 1
    elif number > 0:
        positive += 1
    else:
        negetive += 1

print(zero, positive, negetive)

