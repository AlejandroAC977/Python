x = [4,8,2,10,6,10, 22, 100, 1, 2, 33, 102, 101, 5024]

def segundoMayor(ls=[]):
    second = 0
    pri = 0
    for r in ls:  
        if r > pri:
            second = pri
            pri = r
        else:
            pass


    return print(second)

    

segundoMayor(x)