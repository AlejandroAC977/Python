def caseMatch(m, num1, num2):
    match m:
        case 's':
            return num1 + num2
        case 'r':
            return num1 - num2
        
print(caseMatch('s', 5, 7))