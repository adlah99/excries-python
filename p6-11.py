while True:
    x = input("Enter postive number :")
    try:
        x =float(x)
    except ValueError:
        print(x,"can't convert to number")
        continue
    except:
        print("unexpected error")
        exit()
    if x<=0:
        print(x,"not postive")
        continue
    print(x)
    