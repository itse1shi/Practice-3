def process(string):
    index_operation = -1
    operation = ''

    for i in range(len(string)):
        if string[i] in '+-*':
            index_operation = i
            operation = string[i]
            break

    number1 = num1(string, index_operation)
    number2 = num2(string, index_operation)

    if operation == '*':
        ans = number1 * number2
    elif operation == '+':
        ans = number1 + number2
    elif operation == '-':
        ans = number1 - number2

    result = encode_number(ans)
    print(result)

def num1(string, index_operation):
    part = string[:index_operation]
    return decode_number(part)

def num2(string, index_operation):
    part = string[index_operation + 1:]
    return decode_number(part)

def decode_number(part):
    digits = {
        "ONE": 1,
        "TWO": 2,
        "THR": 3,
        "FOU": 4,
        "FIV": 5,
        "SIX": 6,
        "SEV": 7,
        "EIG": 8,
        "NIN": 9,
        "ZER": 0
    }

    number = 0

    num_digits = len(part) // 3

    for i in range(0, len(part), 3):
        chunk = part[i:i+3]
        if chunk in digits:
            power = num_digits - 1
            number += digits[chunk] * (10 ** power)
            num_digits -= 1 
    
    return number

def encode_number(num):
    digits_to_words = {
        0: "ZER",
        1: "ONE",
        2: "TWO",
        3: "THR",
        4: "FOU",
        5: "FIV",
        6: "SIX",
        7: "SEV",
        8: "EIG",
        9: "NIN"
    }
    
    num_str = str(num)
    result = ""
    
    for digit_char in num_str:
        digit = int(digit_char)
        result += digits_to_words[digit]

    return result

string = str(input())
process(string)

