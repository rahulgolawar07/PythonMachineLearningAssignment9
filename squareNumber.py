def squareNumber(num):
    square = num * num
    return square
    

def main():
    no = int(input("Enter number to find square:"))
    sqr = squareNumber(no)
    print(f'Square of {no} is {sqr}')

if __name__ == "__main__":
    main()