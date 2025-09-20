from statistics import mean
admin_username = "admin"
admin_password = "password"
gradeDict = {"Amy": 78, "Kat" : 65, "Han": 60,}
def login():
    print("student grading system")
    username = input("insert username")
    password = input("insert password")

    if username == admin_username and password == admin_password:
       print("login successfull!/n")
       return True
    else:
       print("access denied./n")
       return False
def add_grade():
    name = input("enter student name: ")
    grade = int(input("enter grade: "))
    gradeDict[name] = grade
    print("grade saved.")
def remove_student():
    name= input("enter studet name to remove: ")
    if name in gradeDict:
        del gradeDict[name]
        print("student removed")
    else:
        print("student not found")
def average_grades():
    if gradeDict:
        print("average grade:", mean(gradeDict.values()))
    else:
         print("no student found")
         
if login():
    print("you are now inside the system!")
    add_grade()
    remove_student()
    average_grades()
