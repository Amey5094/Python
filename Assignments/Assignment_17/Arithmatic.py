def Add(No1, No2):
    Ans = No1 + No2
    print("Addition of No1 and No2 is:", Ans)


def Sub(No1, No2):
    Ans = No1 - No2
    print("Substraction of No1 and No2 is:", Ans)


def Mult(No1, No2):
    Ans = No1 * No2
    print("Multiplication of No1 and No2 is:", Ans)


def Div(No1, No2):
    if No1 == 0:
        print("Cannot do divisile on 0")
    elif No2 == 0:
        print("Cannot do divisile on 0")
    else:
        Ans = No1 / No2
        print("Division of No1 and No2 is:", Ans)
