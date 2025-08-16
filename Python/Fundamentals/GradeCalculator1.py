subject=int(input("Please enter the number of subjects:"))
total=0
for i in range(subject):
    marks=int(input(f"Please enter marks for subject {i+1}:"))
    total+=marks
    average=total/subject
    i+=1
print("Total is {}".format(average))
if average>=90:
    print("Your Grade is A")
elif average==80 or average<=89:
    print("Your Grade is B")
elif average==70 or average<=79:
    print("Your Grade is C")
elif average==60 or average<=69:
    print("Your Grade is D")
else:print("Your Grade is B")