import re

def validate_name(name):
    pattern = r"^[A-Za-z ]{3,30}$"
    return re.fullmatch(pattern, name)


def validate_address(address):
    pattern = r"^[A-Za-z0-9\s,./-]{10,100}$"
    return re.fullmatch(pattern, address)


def validate_student_id(student_id):
    pattern = r"^STU\d{4}$"
    return re.fullmatch(pattern, student_id)


def validate_password(password):
    pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,16}$"
    return re.fullmatch(pattern, password)


def register_student():
    name = input("Enter Name: ")
    if not validate_name(name):
        print("Invalid Name")
        return None, None

    address = input("Enter Address: ")
    if not validate_address(address):
        print("Invalid Address")
        return None, None

    student_id = input("Enter Student ID: ")
    if not validate_student_id(student_id):
        print("Invalid Student ID")
        return None, None

    password = input("Enter Password: ")
    if not validate_password(password):
        print("Invalid Password")
        return None, None

    print("Registration Successful")
    return student_id, password


def login_student(registered_id, registered_password):
    login_id = input("Enter Login ID: ")
    login_password = input("Enter Login Password: ")

    if login_id == registered_id and login_password == registered_password:
        print("Login Successful")
    else:
        print("Invalid Student ID or Password")


# Main Program
student_id, password = register_student()

if student_id and password:
    login_student(student_id, password)