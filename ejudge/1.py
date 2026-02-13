def valid(a):
    while a != 0:
        if (a % 10) % 2 == 0:
            a //= 10
        else:
            return False
    return True


a = int(input())

if valid(a):
    print("Valid")
else:
    print("Not valid")