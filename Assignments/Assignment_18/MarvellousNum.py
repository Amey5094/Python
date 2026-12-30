def ChkPrime(no):
    if no <= 1:
        return False

    i = 2
    while i * i <= no:
        if no % i == 0:
            return False
        i = i + 1

    return True
