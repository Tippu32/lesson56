class student:
    grade=10
    name="khan"
    def introduction(self):
        print("Hi iam a student of grade",self.grade,"and my name is",self.name)
    def details(self):
            print("Student details:")
            print("Grade:", self.grade)
            print("Name:", self.name)
s1=student()
s1.introduction()
s1.details()