students=[]
while True:
    print("Wlecome to the Student Data Organizer!")
    print(" Select an option:")
    print("1.Add Student")
    print("2.Display All Student")
    print("3.Update Student Information")
    print("4.Delete Student")
    print("5.Display Subjects offered")
    print("6.Exit")
    choice=int(input("Enter your Choice: "))
    if choice==1:
        print("\nEnter student details:")
        student_id=(input("Student ID:"))
        name=input("Name:")
        age=int(input("Age:"))
        grade=input("Gread:")
        dob=input("Date of Birth(YYYY-MM-DD)")
        subject=input("Subject(comma-sepration)").split(",")
        student={
            "ID":student_id,
            "name":name,
            "age":age,
            "grade":grade,
            "dob":dob,
            "subject":subject
        }
        students.append(student)
        print("\nstudent added successfully!")
        
    elif choice==2:
            print("\n---Display all Student---")
            if len(student)==0:
                print("no student record found")
            else:
                for student in students:
                     print(
                        f"Student ID:{student['ID']}|"
                        f"Name:{student['name']}|"
                        f"Age:{student['age']}|"
                        f"Grade:{student['grade']}|"
                        f"Subject:{','.join(student['subject'])}"
                     )
    elif choice==3:
         update_id=input("\nEnter Student ID to update:")
         found=False
         for student in students:
              if student["ID"]==update_id:
                   print("\nEnter new details:")
                   student["name"]=input("New Name:")
                   student["age"]=input("New Age:")
                   student["grade"]=input("New Grade:")
                   student["dob"]=input("New Date of Birth:")
                   student["subjects"]=input("New Subjects(comma-separated):").split(",")
                   print("\nStudent information updated successfully!")
                   found=True
                   break
              if found==False:
               print("Student not found.")


    elif choice==4:
          delete_id=input("\nEnter Student ID to delete:")
          found=False
          for student in students:
               if student["ID"]==delete_id:
                    students.remove(student)
                    print("\nStudent deleted successfully!")
                    found=True
                    break
          if found==False:
               print("Student not found.")
    elif choice==5:
          all_subjects=[]
          for student in students:
               for subject in student["subjects"]:
                    subject=subject.strip()
                    if subject not in all_subjects:
                         all_subjects.append(subject)
                         print("\n---Subjects Offered---")
                    if len(all_subjects) ==0:
                      print("No subjects available.")
                    else:
                         for subject in all_subjects:
                              print(subject)
    elif choice==6:
        print("\nExiting program...")
        break
    else:
         print("\nInvalid choice.Please try again,")
             