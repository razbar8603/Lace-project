from LACE_PATTERNS.LACE_PATTERNS import Patterns
import main
import dect

def gcd(a,b):
    if b==0:
       return a
    return gcd(b,a%b)

def CHECK_ROWS_AND_COLS(X,Y,Pattern,Limited_X,Limited_Y):
    row= Patterns[Pattern]["rows"]
    cols= Patterns[Pattern]["cols"]
    Limited_Area=Limited_X*Limited_Y
    Rrows=X
    Rcols=Y

    if X%row!=0:
        Rrows= gcd(X,row)
    if Y%cols!=0:
        Rcols=gcd(Y,cols)

    Rarea=Rrows*Rcols

    if Limited_Area<Rarea:
        Rrows= gcd(Limited_X,Rrows)
        Rcols= gcd(Limited_Y,Rcols)
        print("The Canvas is to big, the proggram will change the canvas to the best output:",Rrows,Rcols)

    return(Rrows,Rcols)
