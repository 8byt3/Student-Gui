import tkinter as tk 
#for creat a window.
class Student:
#create class    
    def __init__(self,student_id,name,department):
#for creat new student object
        self.student_id = student_id
        #given student id save in student_id
        self.name = name
        #given student name save in name
        self.department = department
        #given student department save in department
    def get_info(self):
        #for get student info
        return f"{self.student_id}-{self.name}-{self.department}"
        #show student information.            
    def add_student():
        #when click the button add student this fuction will be called.
        student_id = id_entry.get().strip()
        #get student id and remove empty space.
        name= name_entry.get().strip()
        #get student name.
        department = department_entry.get().strip()
        #get student department.
        if not student_id or not name or not department:
            #if field is empty show a error message.
            result_label.config(text="Please fill in all fields.")
            #get out of the function and do not add student.
            return
        student = Student(student_id, name, department)
        #create new student object.
        result_label.config(text=student.get_info())
        #show student information.
window = tk.Tk() # main window.
window.title("Student Information") # window title.
window.geometry("400x300") # window size.

tk.Label(window, text="Student ID:").pack()
#create label for student id.
id_entry = tk.Entry(window)
#create entry for student id.
id_entry.pack()
# put entry in window.

tk.Label(window, text="Name:").pack()
name_entry = tk.Entry(window)
name_entry.pack()

tk.Label(window, text="Department:").pack()
department_entry = tk.Entry(window)
department_entry.pack()

tk.Button(window, text="Add Student", command=Student.add_student).pack()
result_label = tk.Label(window, text="")
result_label.pack()
window.mainloop() # run the window.