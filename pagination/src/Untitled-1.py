def subtract(a,b):
    print("subtraction:",a-b)
subtract(10,4)

def student_info(name,age,city):
           
    print("Name:",name)
    print("Age:",age)
    print("City:",city)

student_info(age=20,name="Riya",city="Delhi") 



#keyword Argument
def employee_info(id,name,salary,city,age):
    print("Id:",id)
    print("Name:",name)
    print("City:",city)
    print("Salary:",salary)
    print("Age:",age)
employee_info(id=101,name="Mahesh",city="Faridabad",salary=25000,age=26)

#Default Argument


def greet(name="Riya"):
    print("Hello",name)