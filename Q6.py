students={"Rahim": 78,"Salma":92,"Karim":35,"Nila":64}
name=''
highest_mark=0
for key,value in students.items():
    if(highest_mark<value):
        highest_mark=value
        name=key
   
print(f"The highest scorer is {name}")








