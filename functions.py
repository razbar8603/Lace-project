from dect import Patterns, Stitch_CM
import main
import dect

def binary_check(left,right):
        while left <= right:
        mid = (left + right) // 2
        if areas[mid] >= target_area:
            best = needles_dict[areas[mid]]
            right = mid - 1
        else:
            left = mid + 1

def check_rows_and_cols(X,Y,Pattern,Limited_X,Limited_Y):
    rows= Patterns[Pattern]["rows"]
    cols= Patterns[Pattern]["cols"]
    Limited_area = Limited_X * Limited_Y

    if X<rows:
        Rrows= rows
    else:
        Rrows = (X // rows) * rows
    if Y<cols:
        Rcols=cols
    else:
        Rcols = (Y // cols)*cols

    Rarea= Rrows*Rcols
    if Rarea>Limited_area:
        if Limited_X<rows or Limited_Y<cols:
            return None
        Rrows = (Limited_X // rows) * rows
        Rcols = (Limited_Y // cols)*cols
    return(Rrows,Rcols)

def how_much_yarn(Pattern,Yarnlim,rows, cols,needle):
    
