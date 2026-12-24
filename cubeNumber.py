def findCubeNmber(num):
    cube = num ** 3
    return cube

def main():
    no = int(input("Enter number to find cube:"))
    res = findCubeNmber(no)
    print(res)

if __name__ == "__main__":
    main()