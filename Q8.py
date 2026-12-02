students={"Rahim": 78,"Salma":92,"Karim":35,"Nila":64}

def get_grade(marks):
    if(marks >=80):
        return 'A+'
    elif(marks >=60 and marks<=79):
        return 'B'
    elif (marks >=40 and marks <=59):
        return 'C'
    elif (marks <40):
        return 'FAIL'

for key,value in students.items():
    print(f"{key} ---> {get_grade(value)}")
 












