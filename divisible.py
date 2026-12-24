def chkDivisible(num):
    if (num % 3 == 0) and (num % 5 == 0):
        return True
    else:
        return False

def main():
    no = int(input("Enter number:"))
    res = chkDivisible(no)
    if res:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by 3 and 5")

if __name__ == "__main__":
    main()