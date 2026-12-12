value = False
while not value:
    try:
        n = int(input("Enter a number:"))
        if n % 2 == 0:
            print("bye") 
            n = int(input("Enter an odd number:"))
            value = True
    except ValueError:
        print("Invalid Input.")