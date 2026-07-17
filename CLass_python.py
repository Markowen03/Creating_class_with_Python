class College_S:
    def __init__(self, name, gpa):
        self.__name = name
        self.__gpa = gpa

    def get_gpa(self):
        return self.__gpa

    def display(self):
        print("Name:", self.__name)
        print("GPA:", self.__gpa)
        print()


College = [
    College_S("Bato", 1.75),
    College_S("Inday Sara", 1.75),
    College_S("Trillianes", 1.00),
    College_S("Duterte", 2.00),
    College_S("Leni", 1.00)
]

print("Students GPA in College:")
print("")

for student in College:
    if student.get_gpa() <= 1.75:
        student.display()