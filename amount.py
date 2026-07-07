expenses=[]
while True:
    c=input("1 add 2 view 3 exit:")
    if c=="1":
        expenses.append(float(input("Amount:")))
    elif c=="2":
        print(expenses,"total=",sum(expenses))
    else: break
