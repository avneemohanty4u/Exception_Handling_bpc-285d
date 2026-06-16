try:
    number=int(input("type a number : "))
    print("the you have entered is " , number)
except ValueError as ex:
    print("exception is" , ex)