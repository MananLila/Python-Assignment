class student:
    def __init__(self,student_id,student_name, student_class = None):
        self.student_id = student_id
        self.student_name = student_name
        self.student_class = student_class

    def __str__(self):
        return(f"\bstudent_id:{self.student_id}\n"
               f"student_name:{self.student_name}\n"
               f"student_class:{self.student_class}")
    
student1 = student(1024230025,"Manan Lila","2nd year")
student2 = student(1024170127,"Ameya Choudaha","2nd year")

print("student1:\n", student1)
print("\nstudent2:\n",student2)