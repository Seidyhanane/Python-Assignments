a=input("Enter your username:")
if a=="HananeSeidy" :
    b=(input("Enter your password:"))
    if b=="15h15" :
        print("Wellcom!")
        print("1. masahat")
        print("2. mohit")
        c=int(input("which one?"))
        if c!=1 and c!=2:
            print("Invalid!")
            exit()
        print("1. morabaa")
        print("2. mostatil")
        d=int(input("which one?"))
        if d!=1 and d!=2:
            print("Invalid!")
            exit()
        if c==1:
            if d==1:
                e=int(input("zel?"))
                print(e*e)
            if d==2:
                e=int(input("tool?"))
                f=int(input("arz?"))
                print(e*f)
        if c==2:
            if d==1:
                e=int(input("zel?"))
                print(e*4)
            if d==2:
                e=int(input("tool?"))
                f=int(input("arz?"))
                print((e+f)*2)
    

    else:
        print("Wrrong!")
        exit()
else:
    print("Wrrong!")
    exit()
    

   
