import uuid

class User:
    def __init__(self, fullname, email, password, usertype="User"):
        self.userid = str(uuid.uuid4())
        self.usertype = usertype
        self.fullname = fullname
        self.email = email
        self.password = password

    def update_email_password(self, new_email, new_password):
        isvalid, message = self.validate_credentials(new_email, new_password)

        if isvalid:
            self.email = new_email
            self.password = new_password
            return f"The email: {self.email} and password have been updated"
        else:
            return message

    def validate_credentials(self, email, password):
        """Validate new email + password relative to current ones."""
        message = ""
        valid_email = False
        valid_password = False

    # validate email if doesn't contain an @ sign or . sign then email is invalid
        # if the email is not at least 5 characters then email is invalid
        if len(email) > 5 and "@" in email and "." in email and self.email != email:
            valid_email = True
        else:
            message = f"The entered email is invalid: {email}"

        # validate password if at least 5 characters then valid and name same as previous password
        if len(password) >= 5 and self.password != password:
            valid_password = True
        else:
            if not message:
                message = f"The entered password is invalid: {password}"

        isvalid = valid_email and valid_password

        if isvalid and not message:
            message = "Credentials are valid."
        return isvalid, message


def validate_fullname(self, newname):
    # Trim whitespace
    newname = newname.strip()

    if not newname:
        return False, "Name cannot be empty."

    # Split name into parts
    parts = newname.split()

    # Must contain at least 2 words
    if len(parts) < 2:
        return False, "Please enter first and last name."

    # Validate each part
    for part in parts:
        # Check for digits
        if any(ch.isdigit() for ch in part):
            return False, "Names cannot contain numbers."

        # Allow only letters and hyphens
        if not all(ch.isalpha() or ch == "-" for ch in part):
            return False, "Names may only contain letters and hyphens."

        # Check length
        if len(part) < 2:
            return False, "Each name part must be at least 2 characters."

    return True, "Name is valid."

class Learner(User):
    def __init__(self, fullname, email, password):
        super().__init__(fullname, email, password, usertype = "Learner")
        self.courses = []

    def enroll_course(self, course):
        """Enroll in a course if not already enrolled."""
        if course not in self.courses:
            self.courses.append(course)
            return f"Enrolled in course: {course.courseno} and {course.coursename}"
        else:
            return f"All ready enrolled in: {course.courseno} and {course.coursename}"

    def drop_course(self, course):
        """Drop a course if enrolled."""
        if course in self.courses:
            self.courses.remove(course)
            return f"Dropped {course.courseno} and {course.coursename}"
        else:
            return f"Not enrolled in {course.courseno} and {course.coursename}"

class Instructor(User):
    def __init__(self, fullname, email, password):
        super().__init__(fullname, email, password, usertype="Instructor")
        self.courses = []

    def add_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            message = f"Course: {course.courseno} and {course.coursename} was added"
        else:
            message = f"There is all ready a course for {course.courseno} and {course.coursename}"
        return message

    def remove_course(self, course):
        if course in self.courses:
            self.courses.remove(course)
            return f"Course {course.courseno} removed"
        else:
            return f"Course {course.courseno} is not assigned"















