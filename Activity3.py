try:
    i=int(input("Enter The Number,"))
    c=int(input("Enter the second  number"))
    print(i/c)
except ZeroDivisionError:
    print("Second should not Be Zero,")
finally:
    print("Thanks for using,")
