class ClassroomManagementSystem:
      def __init__(self):
        self.password="Aman@2127"
        self.students = {
            "1":{"name":"Aman Sinha","Age":19,"Rollno":1,"Gender":"Male"},
            "2":{"name":"Roshan Khadka","Age":20,"Rollno":2,"Gender":"Male"},
            "3":{"name":"Chitranshi Singh","Age":18,"Rollno":3,"Gender":"Female"},
            "4":{"name":"Swati Mishra","Age":18,"Rollno":4,"Gender":"Female"},
            "5":{"name":"Rohit Patel","Age":20,"Rollno":5,"Gender":"Male"},
            "6":{"name":"Sujit Patel","Age":20,"Rollno":6,"Gender":"Male"},
            "7":{"name":"Vedant Mody","Age":18,"Rollno":7,"Gender":"Male"},
            "8":{"name":"Subhash Napit","Age":21,"Rollno":8,"Gender":"Male"},
            "9":{"name":"Rishi Singh","Age":20,"Rollno":9,"Gender":"Male"},
            "10":{"name":"Aditya Rai","Age":21,"Rollno":10,"Gender":"Male"}
       }
        self.teachers = [
            {"name":"RaviKant Mishra","Speciality":"Maths"},
            {"name":"Aditya Gopal Singh","Speciality":"Physics"},
            {"name":"Priya Jangid","Speciality":"Physicology"},
            {"name":"Sumit Sinha","Speciality":"Web Designing"},
            {"name":"Priyanka Shah","Speciality":"English and Speaking Skills"},
            {"name":"Ritesh Kumar","Speciality":"Chemistry"},
            {"name":"Archana Deshmukh","Speciality":"IP"}
        ]
      

      def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        age = input("Enter Student Age: ")
        rollno = input("Enter Student RollNo: ")
        gender = input("Enter Student Gender: ")
        self.students[student_id] = {
            "name": name,
            "age": age,
            "rollno":rollno,
            "gender":gender
        }
        print(f"Student {name} added successfully.")
                                                 
      def view_student(self):
         student_id=input("Enter Student ID:")
         student=self.students.get(student_id)
         if student:
            print(f"ID:{student_id}, Name:{student['name']}, Age:{student['age']}, RollNo:{student['rollno']}, Gender:{student['gender']}")
         else:
            print("Student Not Found")
      

      def view_all_students(self):
        if not self.students:
            print("No students available.")
        else:
            for student_id, student in self.students.items():
                print(f"ID: {student_id}, Name: {student['name']}")
      
      def remove_student(self):
         student_id=input("Enter Student ID to remove:")
         if self.students.pop(student_id, None):
            print(f"Student ID{student_id} removed successufully.")
         else:
            print("Student Not Found.")
      
      def add_teachers(self):
         name=input("Enter Teacher's name:")
         Speciality=input("Enter Teacher'speciality:")
         self.teachers.append({"name":name, "speciality":Speciality})
         print(f"Teacher{name} added successfully.")

      def view_teachers(self):
         if not self.teachers:
            print("No teachers available.")
         else:
            for teacher in self.teachers:
               print(f"Name:{teacher['name']},Speciality:{teacher['Speciality']}")
      
      def main(self):
         print("Welcome to Classroom Management System")
         entered_password=input("Enter password:")
         if entered_password!=self.password:
            print("Incorrect password.")
            return
         while True:
            print("\n1. Add Students\n2. View Students\n3. View All Students\n4. Remove Students\n5. Add Teacher\n6. View Teacher\n7. Exit")
            choice=input("Choose an option:")
            if choice=='1':
               self.add_student()
            elif choice=='2':
               self.view_student()
            elif choice=='3':
               self.view_all_students()
            elif choice=='4':
               self.remove_student()
            elif choice=='5':
               self.add_teachers()
            elif choice=='6':
               self.view_teachers()
            elif choice=='7':
               print("Exiting the system.")
               break
            else:
               print("Invalid Choice.")

if __name__ == "__main__":
    system = ClassroomManagementSystem()
    system.main()         
      

         
      

            
            
          
            
            
                  
                  
        
      


        


          

        