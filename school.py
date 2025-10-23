# class Imams:
#     def __init__(self, name, number, location, title):
#         self.name = name
#         self.number = number
#         self.location = location
#         self.title = title

#     def get_to_know(self):
#         print(f"{self.name} has the title of: {self.title}. They a.s are resting in {self.location} and they are our {self.number}th Imam a.s")
        

# imam_Jafar = Imams("Jafar", 6, "Madinah", "Sadiq")

# imam_Jafar.get_to_know()






# class Students:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def get_info(self):
#         print(f"{self.name} is {self.age} old. They have a grade of {self.grade}")

#     def update_grade(self, grade):
#         # self.grade = int(input("What is the new grade? "))
#         self.grade = grade
#         print(f"Here is the updated grade for {self.name}: {self.grade} ")
#         #did this on my own



# student1 = Students("Kazim", 22, 100)
# student2 = Students("MJR", 34, 80)

# student1.get_info()
# student2.get_info()
# student1.update_grade(95)





# Challenge 🚀: Classroom Manager

# Create a Classroom class.

# It should have a list to store Student objects.

# Add methods to Classroom:

# add_student(student) → Adds a Student object to the classroom. ***********

# show_students() → Loops through all students in the classroom and calls their get_info() method.

# Test it by:

# Creating 2–3 students.

# Adding them to a classroom.

# Displaying all students with show_students().

# This introduces you to:

# Composition (a classroom has students).

# Working with lists of objects.

# Making objects collaborate with each other.



# Add a method remove_student(self, student) to the Classroom class.

# When called, it should remove that student from self.students.

# Think about: how do you know which student to remove? By object reference, by name, or something else?

# 🔹 Challenge 2: Class Average Grade

# Add a method class_average(self) that:

# Loops over all students in self.students

# Collects their grades

# Returns the average



# class Classroom:
#     def __init__(self, subject, teacher):
#         self.subject = subject
#         self.teacher = teacher

#         self.students = []

#     def add_student(self, student):
        
#         self.students.append(student)



#     def show_students(self):
#         for student in self.students:
#             student.get_info()


#     def remove_student(self, student):
#         if student in self.students:
#             self.students.remove(student)
            
#         else:
#             print("Student is not in this class ")

#     def class_average(self):
#         average = 0
#         total = 0
#         for student in self.students:
#             total += student.grade
#             average = total/len(self.students)
#         print(average)
# #Did this all on my own





# student3 = Students("Brandon", 27, 75)

# math = Classroom("Math", "Warsami")

# math.add_student(student3)
# math.show_students()

# math.add_student(student1)
# math.show_students()

# math.remove_student(student1)

# math.show_students()

# math.remove_student(student1) #Student no longer is in the class

# math.add_student(student1)
# math.add_student(student2)


# math.class_average()

# english = Classroom("English", "Gurske")



# social_studies = Classroom("Social Studies", "Martin")

# fitness = Classroom("Fitness", "Wilcox")


#Challenge 3

# School (new)

# Attributes: name, address, classrooms (list).

# Methods:

# add_classroom(classroom) → add a Classroom object to the school.

# remove_classroom(classroom) → remove a Classroom object.

# show_all_students() → loops through all classrooms, calls show_students() for each.

# school_average() → calculates the average grade across all students in all classrooms.

# class School:
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address
#         self.classrooms = []

#     def show_classrooms(self):
#         for classroom in self.classrooms:
#             print(classroom.subject)

#     def add_classroom(self, classroom):
#         self.classrooms.append(classroom)

#     def remove_classroom(self, classroom):
#         self.classrooms.remove(classroom)

#     def show_all_students(self):
#         for classes in self.classrooms:
#             classes.show_students()
#     def school_average(self):
#         total = 0
#         average = 0
#         total_students = 0
#         for classroom in self.classrooms:
#             total_students += len(classroom.students)
#             for student in classroom.students:
#                 total+= student.grade
#                 print(f"total is {total}")
#                 average = total / total_students
#         print(average)


# bje = School("BJE", "RICHMOND, TX")

# bje.add_classroom(fitness)
# bje.add_classroom(social_studies)
# bje.add_classroom(math)
# bje.add_classroom(english)

# bje.school_average()





# testt = ["a", "b", "k", "y", "z"]
# print(testt["z"])







# Step 1: Deepen the School Example

# Goal: Learn to manipulate nested objects and their attributes.

# Add Multiple Grades per Student

# Modify Student so each student has a grades list instead of a single grade. (Did everything up to here)

# Update class_average() and school_average() to calculate averages from lists of grades.
#updated class_average() now I have to do school_average() ********************************



# This forces you to loop through students → grades → classroom → school.

# ************* DONE WITH STUFF ABOVE ^^^ ************




# Find Top Student in School

# Add a method top_student() in School that goes through all classrooms and all students to find the highest average.

#(Might need a holding variable insha'Allah good thought to start off)***********************

# Output the student name and their classroom.

#DONE ^^^^^^^




# Step 2: Add More Nested Layers

# Goal: Practice multiple layers of objects interacting.

# Create a Club class:

# Attributes: name, members (list of students)

# Methods: add_member(), show_members()

# ***** DONE ********* ^^^^

# Update Student class to have an attribute clubs (list of Club objects they belong to).

#******Perhaps add a method which appends club objects into the club lists. If a student is part of a particular club that club is added to their club list. ********

#DONE ^^^^

# Example challenge:

# Find all students in a school who belong to a specific club.

#DONE ^^^





# Step 3: Nested Aggregations & Calculations

# Goal: Master loops through nested objects and combined calculations.

# School-level reports:

# Average grade per club.

# Total number of students in clubs vs total school students.

# List all clubs a student is in.

# Classroom-level reports:

# List students with grades above a threshold.

# Sort students by average grade.








# Step 4: Dynamic Nested Object Manipulation

# Goal: Learn to move objects between nested structures.

# Move a Student from one Classroom to another.

# Remove a student from a club and ensure all references are updated.

# Promote students: add a grade_level attribute, and move them to a new classroom each year.

# Step 5: Realistic Nested System

# Goal: Simulate a mini school ecosystem.

# Classes: School, Classroom, Student, Teacher, Club.

# Actions:

# Add/remove students and classrooms.

# Assign students to clubs.

# Calculate averages at classroom, school, and club levels.

# Generate reports: top students, students in multiple clubs, class rankings.




#Students Class

class Students:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.grades = []
        self.clubs = []

    def get_info(self):
        print(f"{self.name} is {self.age} old. Here are there grades: {self.grades}")

    def input_grades(self, grade):
        self.grades.append(grade)


    def update_grade(self, grade):        
        index_holder = []
        
        for i in range(len(self.grades)):
            print(f"{i}: {self.grades[i]}")
            if self.grades[i] == grade:
                index_holder.append(i)
        self.which_index = int(input(f"You want to change the following Grade: {grade}. It appears in the following index(es): {index_holder}. Which one do you want to update? ")) #list should show the indices
        new_grade = int(input("What is the new grade? "))
        self.grades[self.which_index] = new_grade
        # for index in index_holder:
        #     if index == which_index:
        #         self.grades[which_index] = grade
        print(self.grades)
        #Did it on my own Alhamdulillah

    def grade_average(self):
        total = 0
        the_average = 0
        if len(self.grades) == 0:
            return 0
        for grade in self.grades:
            total += grade
        the_average = total / len(self.grades)
        return the_average

    def the_clubs(self, club):
        if self in club.members:
            self.clubs.append(club)
    







student1 = Students("Kazim", 22)
student2 = Students("MJR", 34)

student1.input_grades(100)
student1.input_grades(80)
student1.input_grades(100)
student1.input_grades(79)
student1.input_grades(69)
student2.input_grades(88)

student1.get_info()
student2.get_info()
# student1.update_grade(100)
# student1.update_grade(69)
# print(student1.grades)





##Commented everything out here. Will uncomment once I adjust the student class


class Classroom:
    def __init__(self, subject, teacher):
        self.subject = subject
        self.teacher = teacher

        self.students = []

    def add_student(self, student):
        
        self.students.append(student)



    def show_students(self):
        for student in self.students:
            student.get_info()


    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)
            
        else:
            print("Student is not in this class ")

    def class_average(self):
        average = 0
        total = 0
        total_grade = 0
        for student in self.students:
            for grade in student.grades:
                total += grade
                total_grade += 1
        if total_grade > 0: 
            average = total/total_grade
        print(f"Class Average is: {average}")
        return average
    



        
#Did this all on my own





student3 = Students("Brandon", 27)

math = Classroom("Math", "Warsami")

math.add_student(student3)
math.show_students()

math.add_student(student1)
math.show_students()

math.remove_student(student1)

math.show_students()


math.add_student(student1)
math.add_student(student2)


math_average = math.class_average()
print(f"Math class average is {math_average}") #Doing this to test


english = Classroom("English", "Gurske")



social_studies = Classroom("Social Studies", "Martin")

fitness = Classroom("Fitness", "Wilcox")





# Update class_average() and school_average() to calculate averages from lists of grades.
#updated class_average() now I have to do school_average()

class School:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.classrooms = []

    def show_classrooms(self):
        for classroom in self.classrooms:
            print(classroom.subject)

    def add_classroom(self, classroom):
        self.classrooms.append(classroom)

    def remove_classroom(self, classroom):
        self.classrooms.remove(classroom)

    def show_all_students(self):
        for classes in self.classrooms:
            classes.show_students()
    def school_average(self):
        total = 0
        average = 0
        total_grade = 0
        for classroom in self.classrooms:
            for student in classroom.students:
                for grade in student.grades:
                    total += grade
                    total_grade += 1
        if total_grade > 0:
            average = total/total_grade
        print(f"School Average is: {average}")
        return average
    def top_student(self):
        highest_student_grade = 0
        student_name = ""
        for classroom in self.classrooms:
            for student in classroom.students:
                if student.grade_average() > highest_student_grade:
                    highest_student_grade = student.grade_average()
                    student_name = student
        print(f"{student_name} in {classroom}: {highest_student_grade}")
        return student_name
        


bje = School("BJE", "RICHMOND, TX")

bje.add_classroom(fitness)
bje.add_classroom(social_studies)
bje.add_classroom(math)
bje.add_classroom(english)

bje.school_average()





class Club:
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_members(self, student):
        self.members.append(student)

    def show_members(self):
        for member in self.members:
            print(member.name)


misso = Club("Misso")

misso.add_members(student1)
misso.add_members(student3)

misso.show_members()


