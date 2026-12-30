import dect
import functions

pattern_choice = input("Enter pattern that you would like: ")
yarn_limit = int(input("Enter if you are limited in yarn, if yes type how much yarn balls do you have (100 g is 400mm): "))
height = int(input("Canvas height (rows): "))
width = int(input("Canvas width (cols): "))

area = height * width

check_cr = functions.check_rows_and_cols(height, width, pattern_choice, height, width)

