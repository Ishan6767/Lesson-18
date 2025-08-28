try:
    n,m=eval(input("Enter the Number seperated from The comma:"))
    print(n/m)
except SyntaxError:
    print("Numbers should be separated from comma,")