print("welcome to GPA calaulator :")
print("please enter all your letter grades , one per line:")
print("Enter a blank line to designate the end:")
point={'A+':4.0,'A':4.0,'A-':3.67,'B+':3.33,'B':3.0,'B-':2.67,'C+':2.33,'C':2.0,'C-':1.67,'D+':1.33,'D':1.0,'F':0.0}
num_courese = 0
totol_point = 0
done = False
while not done:
    grade =input()
    if grade == '':
        done = True
    elif grade not in point:
        print("unknown grade '{0}' being ignored".format(grade))
    else:
        num_courese +=1
        totol_point += point[grade]
    if num_courese > 0:
        print(" your GPA is {0:.3}".format(totol_point/ num_courese))