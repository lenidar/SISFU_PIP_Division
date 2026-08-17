if __name__ == "__main__":
    a = 0
    b = 0
    c = 0

    #a, b, c = 0, 0, 0

    a = int(input("Input your first number: "))
    b = int(input("Input your second number: "))

    while a > b:
        a = a - b
        #a -= b
        c = c + 1
        #c += 1

    print(f"{c} r {a}")