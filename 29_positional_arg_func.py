# Positional Argument functions:
    # In these Functions we will have more than one arguments
    # So on calling function the sequence you provide values 
    # to the arguments matters.

# Write a function to display studnets information

def students_info(firstname, lastname, dob, school, gender):
    return f"""
            Fullnme: {firstname+" "+lastname}
            Date Of Birth: {dob}
            Gender: {gender}
            School: {school}
            """

# print(students_info("St Xavier School", "Male", "15/January/2002", "Sephan", "Mareek"))
# print(students_info("Ajay", "Sharma", "3/7/1993", "Samata Vidyalaya", "Male"))



# Write a function which will give a subjectwise result of 
# student

def subject_wise_result(physics_marks, chemistry_marks, mathematics_marks, biology_marks):
    subject_marks = {
        "Physics": physics_marks,
        "Chemistry": chemistry_marks,
        "Mathematics": mathematics_marks,
        "Biology": biology_marks
    }

    for subject, marks in subject_marks.items():
        if marks >= 40:
            print(f"{subject} marks are {marks}, Passed")
        else:
            print(f"{subject} marks are {marks}, Failed")

# subject_wise_result(56, 23, 89, 40)
