class student:
    def __init__(self,student_id,student_name):
        self.student_id = student_id
        self.student_name = student_name
    def set_student_class(self, student_class):
        self.student_class = student_class

    def show_attributes(self):
        for attr, value in self.__dict__.items():
            print(f"{attr}: {value}")
    
s = student(1024230025,"Manan Lila")
s.set_student_class("2nd year")
s.show_attributes()