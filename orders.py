title = "menue".upper()
print(title.center(len(title)+10,"*"))
print("")
print("coffee".ljust(15, (".")) + "$1".rjust(2))
print("chocolate".ljust(15, (".")) + "$9".rjust(2))
print("icecoffee".capitalize().ljust(15, (".")) + "$5".rjust(2))

print("")
print("********************************".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("****welcome to zubair coffee****".upper().center(25, (" ")))
print("*                              *".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("********************************".center(25, (" ")))
print(" ")
menue = str(input(" Type M for Menue: ".upper()))
while menue== "M":
   if menue== "M":
    menue= ("menue".upper().center(21, ("*")))
    drinks= ("drinks".upper().rjust(6) + "price".upper().rjust(13,">"))
    coffe= ("coffe".capitalize().ljust(15, ("."))+"1JD".rjust(3))
    icelatte= ("icelatte".capitalize().ljust(15, ("."))+"3JD".rjust(3))
    hotchocolate = ("hotchocolate".capitalize().ljust(15, ("."))+"3.5JD".rjust(3))
    adenian_Tea = ("adenian Tea".capitalize().ljust(15, ("."))+"2JD".rjust(3))
    coffe=("coffe".capitalize().ljust(15, ("."))+"1JD".rjust(3))
    print(menue)
    print(drinks)
    print(coffe)
    print(icelatte)
    print(hotchocolate)
    print(adenian_Tea)
    print(coffe)
    break
   else:
    print("Did not get it! Try again ")
    continue



print("")

print("********************************".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("****welcome to zubair coffee****".upper().center(25, (" ")))
print("*                              *".center(25, (" ")))
print("*                              *".center(25, (" ")))
print("********************************".center(25, (" ")))
print(" ")
print("menue".upper().center(21, ("*")))
print("drinks".upper().rjust(6) + "price".upper().rjust(13))
print("coffe".capitalize().ljust(15, ("."))+"1JD".rjust(3))
print("icelatte".capitalize().ljust(15, ("."))+"3JD".rjust(3))
print("hotchocolate".capitalize().ljust(15, ("."))+"3.5JD".rjust(3))
print("adenian Tea".capitalize().ljust(15, ("."))+"2JD".rjust(3))
print("coffe".capitalize().ljust(15, ("."))+"1JD".rjust(3))


drinks= ("1)" + "coffe".capitalize().ljust(15, (".")) +"1JD".rjust(3) + "\n\n" +
("2)" + "icelatte".capitalize().ljust(15, ("."))+"3JD".rjust(3)) +"\n\n" +
("3)" + "hotchocolate".capitalize().ljust(15, ("."))+"3.5JD".rjust(3)) +"\n\n" +
("4)" + "adenian Tea".capitalize().ljust(15, ("."))+"2JD".rjust(3)) +"\n\n" +
("5)" + "coffe".capitalize().ljust(15, ("."))+"1JD".rjust(3)) 
    )
foods = (("(1)prossted"+ " 4ps ".capitalize().ljust(15, ("."))+"3.25JD\n".rjust(3)) + 
("(2)prossted"+ " 8ps ".capitalize().ljust(15, ("."))+"6.50JD\n".rjust(3)) +
("(3)prossted"+ " 12ps ".capitalize().ljust(15, ("."))+"9.75JD\n".rjust(3)) +
("(4)chicken".capitalize().ljust(15, ("."))+"8JD\n".rjust(3)) +
("(5)pizza".capitalize().ljust(15, ("."))+"9JD\n".rjust(3)) +
("(6) Sandwitch (1)".capitalize().ljust(15, ("."))+"1JD\n".rjust(3)) +
("(7)Rice (1)".capitalize().ljust(15, ("."))+"1JD\n".rjust(3))) 


desire=str(input("\nif you want to order type y: ".lower()))
confirm= "c"

while desire=="y":
    choice= str(input("\nif you want drinks type d, if you want foods type f and if you done type E to exit: ".lower()))
    if choice=="e":
        break
    while choice=="f":
         print(foods)
         orderF=int(input("\nchoose food from (1-7) : "))
         if orderF==1:
             print("you ordered  ", ("(1)prossted"+ " 4ps ".capitalize().ljust(15, ("."))+"3.25JD\n".rjust(3))) 
         elif orderF==2:
             print("you ordered : ", ("(2)prossted"+ " 8ps ".capitalize().ljust(15, ("."))+"6.50JD\n".rjust(3)))
         elif orderF==3:
             print("(3)prossted"+ " 12ps ".capitalize().ljust(15, ("."))+"9.75JD\n".rjust(3))
         elif orderF==4:
             print("(4)chicken".capitalize().ljust(15, ("."))+"8JD\n".rjust(3))
         elif orderF==5:
             print("(5)pizza".capitalize().ljust(15, ("."))+"9JD\n".rjust(3))
         elif orderF== 6:
             print("(6) Sandwitch (1)".capitalize().ljust(15, ("."))+"1JD\n".rjust(3))
         elif orderF== 7:
             print("(7)Rice (1)".capitalize().ljust(15, ("."))+"1JD\n".rjust(3))
         repeat=str(input("\nfor more type f or type c to confirm : ".lower()))
         if repeat== "f":
             continue
         elif repeat=="c":
             print("confirmed")
             break
                 
             
    while choice=="d":
        print(drinks)
        orderD=int(input("\n choose a drink (1-5) : "))
        print("\n choose a drink (1-5)")
        if orderD ==1:
            print("you orderd ", ("1)coffe".capitalize().ljust(15, ("."))+"1JD\n".rjust(3)))
        elif orderD ==2:
            print(" you ordered", "2)icelatte".capitalize().ljust(15, ("."))+"3JD\n".rjust(3))
        elif orderD==3:
            print(" you ordered", ("3)hotchocolate".capitalize().ljust(15, ("."))+"3.5JD\n".rjust(3)))
        elif orderD==4:
            print(" you ordered", ("4)adenian Tea".capitalize().ljust(15, ("."))+"2JD\n".rjust(3)) )
        elif orderD==5:
            print(" you ordered", ("5)coffe".capitalize().ljust(15, ("."))+"1JD\n".rjust(3)))
        repeat=str(input("\nfor more type d or type c to confirm : ".lower()))
        if repeat== "d":
            continue
        elif repeat=="c":
            print("confirmed")
            break   
    else:
            print("Not required\n ")
            continue







