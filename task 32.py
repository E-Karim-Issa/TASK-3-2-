
students =[{"name":"Ali","grades":[19,10,20]},{"name":"Nour","grades":[18,5,15]},{"name":"Ahmed","grades":[16,18,17]}]
for student in students:
    name=student["name"]
    grades= student["grades"]
    avegrades= sum(grades)/len(grades)
    print(f"{name}-Average Grade= {avegrades}")