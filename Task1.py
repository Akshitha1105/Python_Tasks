s=[]

def Student_new():
    name=input("Enter your name: ")
    roll=input("Enter your roll number: ")
    subjects=list(map(str,input("Enter your subjects separated by space: ").split()))
    subject_set=list(set(subjects))
    marks=[]
    for i in range(len(subject_set)):
        mark=int(input(f"Enter marks for {subject_set[i]}: "))
        marks.append(mark)
    st={
        "name": name,
        "roll number": roll,
        "subjects": subject_set,
        "marks": marks
    }
    s.append(st)
    print("Successful")

def Student_data():
    if not s:
        print("No data available")
        return
    for i in range(len(s)):
        print(f"Name: {s[i]['name']}")
        print(f"Roll number: {s[i]['roll number']}")
        print(f"Subjects: {s[i]['subjects']}")
        print(f"Marks: {s[i]['marks']}")


def Show_menu():
    while True:
        print("1. Add Student")
        print("2. Show Data")
        print("3. Exit")
        choice=int(input("Enter your choice:"))
        if choice==1:
            Student_new()
        elif choice==2:
            Student_data()
        elif choice==3:
            print("Database exit")
        else:
            print("Invalid choice")
    
print(Show_menu())