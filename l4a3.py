def roman_num(r):
    roman = {'M': 1000,'D': 500,'C': 100,'L': 50,'X': 10,'V': 5,'I': 1}
    result = 0

    for i in range(0, len(r) - 1):
        if roman[r[i]] < roman[r[i+1]]:
            result -= roman[r[i]]
        else:
            result += roman[r[i]]
    return result + roman[r[-1]]

roman = input("Enter a roman numeral: ")
print("Integer equivalent : ", roman_num(roman))