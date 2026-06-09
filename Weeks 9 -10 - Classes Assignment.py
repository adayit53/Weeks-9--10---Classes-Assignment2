import re

# User Input Validation Check
class Validator:

    @staticmethod
    def validate_id(id_number, max_length):
        return id_number.isdigit() and len(id_number) <= max_length

    @staticmethod
    def validate_required(value):
        return value.strip() != ""

    @staticmethod
    def validate_name(name):
        pattern = r"^[A-Za-z\s]+$"
        return re.match(pattern, name) is not None

    @staticmethod
    def validate_email(email):
        invalid_characters = r"[!#$%^&*()=+<>/?:;\[\]{}\\]"
        return email.strip() != "" and re.search(invalid_characters, email) is None


# Class Parent
class CollegePerson:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def displayInformation(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")


# Class Students Inherits from CollegePerson
class Student(CollegePerson):
    def __init__(self, name, email, student_id, program):
        super().__init__(name, email)
        self.student_id = student_id
        self.program = program

    def displayInformation(self):
        print("\nStudent Record")
        super().displayInformation()
        print(f"Student ID: {self.student_id}")
        print(f"Program of Study: {self.program}")


# Class Instructor Inherits from CollegePerson
class Instructor(CollegePerson):
    def __init__(self, name, email, instructor_id, last_institution, highest_degree):
        super().__init__(name, email)
        self.instructor_id = instructor_id
        self.last_institution = last_institution
        self.highest_degree = highest_degree

    def displayInformation(self):
        print("\nInstructor Record")
        super().displayInformation()
        print(f"Instructor ID: {self.instructor_id}")
        print(f"Last Institution Graduated From: {self.last_institution}")
        print(f"Highest Degree Earned: {self.highest_degree}")


# Validation Input Function
def get_valid_input(prompt, validation_function, error_message):
    while True:
        value = input(prompt).strip()

        if validation_function(value):
            return value

        print(error_message)


# Program List
college_records = []

print("College Records Program")

while True:
    person_type = input("\nEnter individual type: student or instructor: ").lower().strip()

    while person_type not in ["student", "instructor"]:
        print("Invalid type. Please enter student or instructor.")
        person_type = input("Enter individual type: student or instructor: ").lower().strip()

    name = get_valid_input(
        "Enter name: ",
        Validator.validate_name,
        "Invalid name. Name must contain only letters and spaces."
    )

    email = get_valid_input(
        "Enter email address: ",
        Validator.validate_email,
        "Invalid email. Email cannot contain restricted characters."
    )

    if person_type == "student":
        student_id = get_valid_input(
            "Enter Student ID, 7 digits or less: ",
            lambda value: Validator.validate_id(value, 7),
            "Invalid Student ID. It must be numbers only and 7 digits or less."
        )

        program = get_valid_input(
            "Enter program of study: ",
            Validator.validate_required,
            "Program of study is required."
        )

        college_records.append(Student(name, email, student_id, program))

    else:
        instructor_id = get_valid_input(
            "Enter Instructor ID, 5 digits or less: ",
            lambda value: Validator.validate_id(value, 5),
            "Invalid Instructor ID. It must be numbers only and 5 digits or less."
        )

        last_institution = get_valid_input(
            "Enter last institution graduated from: ",
            Validator.validate_required,
            "Last institution is required."
        )

        highest_degree = get_valid_input(
            "Enter highest degree earned: ",
            Validator.validate_required,
            "Highest degree is required."
        )

        college_records.append(
            Instructor(name, email, instructor_id, last_institution, highest_degree)
        )

    again = input("\nWould you like to enter another individual? yes or no: ").lower().strip()

    if again == "no":
        break


# Print All Records after Data is Completion 
print("\nAll College Records")
print("-------------------")

for record in college_records:
    record.displayInformation()