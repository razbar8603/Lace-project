from LACE_PATTERNS.LACE_PATTERNS import Patterns
import main
import dect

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
