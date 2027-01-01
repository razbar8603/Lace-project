from tkinter import Y, Scale

from dect import Needle_Areas
from functions import (
    check_rows_and_cols,
    find_best_needle,
    how_much_yarn,
    draw_pattern,
)

while True:
    PatternCH = input("Enter pattern (diamond / waves / leaves / flowers), or 'q' to quit: ")
    if PatternCH == "q":
        break

    balls = int(input("How many yarn balls do you have? (1 ball = 400 cm): "))
    Yarnlim = balls * 400

    XCanvas = int(input("Canvas rows: "))
    YCanvas = int(input("Canvas cols: "))
    Area= XCanvas*YCanvas
    target_factor = Yarnlim/Area
    Rneedle= find_best_needle(target_factor, Needle_Areas)

    if Yarnlim ==0:
        LimX,LimY= XCanvas,YCanvas
    else:
        max_area = Yarnlim/Needle_Areas[Rneedle]
        if max_area >= Area:
            LimX,LimY= XCanvas,YCanvas
        else:
            scale=(max_area/ Area)**0.5
            LimX= int(XCanvas*scale)
            LimY= int(YCanvas*scale)

    CheckCR = check_rows_and_cols(XCanvas,YCanvas,PatternCH,LimX,LimY)
    if CheckCR is None:
        print("Canvas or yarn limit is too small for even one pattern unit")
        continue
    Rrows,Rcols = CheckCR

    YarnCheck= how_much_yarn(PatternCH,Yarnlim,Rrows,Rcols,Rneedle)
    if YarnCheck>0:
        print(f"chosen needle: {Rneedle} | Yarn used: {YarnCheck} cm")
        draw_pattern(PatternCH, Rrows,Rcols)

