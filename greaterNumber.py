def chkGreater(num1, num2):
    if num1 > num2:
        msg = f'{num1} is greater'
        return msg
    else:
        msg = f'{num2} is greater'
        return msg

def main():
    no1 = int(input("Enter first number:"))
    no2 = int(input("Enter second number:"))
    res = chkGreater(no1,no2)
    print(res)

if __name__ == "__main__":
    main()