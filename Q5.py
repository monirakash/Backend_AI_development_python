students={"Rahim": 78,"Salma":92,"Karim":35,"Nila":64}
total=0
length=0

for key,value in students.items():
    total=total+value
    length=length+1
print(f"Total marks is {total}")
print(f"Average mark is {total/length}")












