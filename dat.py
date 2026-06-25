import pickle
class Student():
    def __init__(self,pname,pdata):
        self.name = pname
        self.data= pdata

student1 = Student("Albert", 123)
file = open("student.dat", "wb")
pickle.dump(file,student1)
file.close()


tempStudent = pickle.load(file)
