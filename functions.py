from dect import Patterns, Stitch_CM, Needles
import main
import dect

def binary_check(left, right):
    values= sorted(options_dict.keys())
    best = None 
    while left <= right:
       mid = (left + right) // 2 
       if values[mid] >= target: 
           best = options_dict[values[mid]]
           right = mid - 1 
       else: 
           left = mid + 1 
    return best

def find_max_canvas(pattern, Yarnlim,x ,y , unit_yarn):
        global target, options_dict
        target=0
        options_dict= {}
        for i in range(1,x+1):
            for j in range(1,y+1):
                cost= i*j*unit_yarn
                leftover= Yarnlim- cost
                newrows = i * len(Patterns[pattern]["grid"]) 
                newcols = j * len(Patterns[pattern]["grid"][0])
                options_dict[leftover]= (cost,newrows, newcols)
        max_yarn,newrows,newcols = binary_check(0, len(options_dict)-1)
        print(f"The amount of yarn is too big!,the maxinum the you can achive is {max_yarn}, and it is {newrows} rows and {newcols} cols ")
        return max_yarn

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

def how_much_yarn(pattern,Yarnlim,rows, cols,needle):
    grid_yarn=0

    for i in range(len(Patterns[pattern]["grid"])):
        row=Patterns[pattern]["grid"][i]
        for point in row:
            grid_yarn+=Stitch_CM[point]

    unit_yarn=grid_yarn*Needles[needle]

    if unit_yarn>Yarnlim:
        print("the amount of yarn is too high!, consider switching pattern,needle or adding more yarn!")
        return 0

    x= rows// len(Patterns[pattern]["grid"])
    y= cols// len(Patterns[pattern]["grid"][0])
    yarn_area=x*y*unit_yarn

    if yarn_area>Yarnlim:
        return find_max_canvas(pattern, Yarnlim, x, y, unit_yarn)

    else:
        return yarn_area


    ## alpha
            #max_units = Yarnlim // unit_yarn 
        #if max_units>=y:
        #    new_x=max_units//y
        #    new_y=y
        #else:
        #    new_x=1
        #    new_y=max_units
        #max_yarn = new_x * new_y * unit_yarn
        #newrows = new_x * len(Patterns[pattern]["grid"]) 
        #newcols = new_y * len(Patterns[pattern]["grid"][0])
        #print(f"The amount of yarn is too big!,the maxinum the you can achive is {max_yarn}, and it is {newrows} rows and {newcols} cols ")
        #return(max_yarn)