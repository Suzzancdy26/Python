def cal1(a,b):
    return a+b
def cal2(a,b):
    return a-b
def cal3(a,b):
    if b!=0:
     return a/b
    else:
       print("undefined")
def cal4(a,b):
    return a*b
while True:
        print("1.Addition\n 2.Subtraction\n 3.Division\n 4.Multiplication\n 5.Exit")
        choice = int(input("Enter your choice(1-5)\n"))
        if choice is 5:
           break
        a = int(input("Enter the number: "))
        b = int(input("Enter the number: "))
        match choice:
           case 1:
            c=cal1(a,b)
            print(f"{c} is the addition\n")
           case 2:
            c=cal2(a,b)
            print(f"{c} is the subtraction\n")  
           case 3:
            c=cal3(a,b)
            print(f"{c} is the divison\n")
           case 4:
            c=cal4(a,b)
            print(f"{c} is the multipication\n")
           case _:
              print("invalid choice\n")

          


    