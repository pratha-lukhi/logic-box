print("Welcome to the pattern Generator and Number Anaiyzer!")
print()

while True:
    print("Select an option :- ")

    print("1. Right-angled Triangle")
    print("2. Pyramid")
    print("3. Left-angled Triangle")
    print("4. Analyze a range of Number")

    print()


    n=int(input("Enter a number from the above choices :- "))

    if n==1:
        for i in range(1,6):
            for j in range(i,0,-1):
                print("*",end=" ")
            print()    

    elif n==2:
        for i in range(1,6):
            for s in range(5-i):
                print(" ",end=" ")
            for j in range(2*i-1):
                print("*",end=" ")
            print()                

    elif n==3:
        for i in range(5,0,-1):
            for s in range(i-1): 
                print(" ",end=" ")
            for j in range(i,6):
                print("*",end=" ")
            print()   

    elif n==4:
        num1=int(input("Enter Starting Number:- "))
        num2=int(input("Enter Ending Number:- "))

        summ=0

        for i in range(num1,num2+1):
            if i%2==0:
                print(i,"is Even Number")
            else:
                print(i,"is add Number")

            summ=summ+i
        print(f"Sum of the total numbers from {num1} and {num2} is :{summ}")

    elif n==5:
        break            

    else:
        print("Invaild Choice")                             