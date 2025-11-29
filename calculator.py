import math
def sum(x,y):
    return x+y

def difference(x,y):
    return x-y

def product(x,y):
    return x*y

def  divide(x,y):
    if(y==0):
        return "denominoter cannot be 0."
    
    return x/y

def squareroot(x):
    return math.sqrt(x)

if __name__ == "__main__":
    
    while True:
        choice = input("Enter your choice \n1.sum \n2.difference \n3.product \n4.divide\n")
        if choice in ("1", "2", "3", "4", "5"):
            if int(choice) ==5:
                x = float(input("input x: "))
                print(f"The square root of {x} is {squareroot(x)}")
                continue
                
            x = float(input("input x: "))
            y = float(input("input y: "))
            if int(choice)==1:
                print("the sum is:", sum(x,y))

            elif int(choice)==2:
                print("the difference is:", difference(x,y))
            
            elif int(choice)==3:
                print("the product is:", product(x,y))

            else:
                print("the quotient is:", divide(x,y))

                
        else:
            print("Enter valid choice.")

        print("Done!")


