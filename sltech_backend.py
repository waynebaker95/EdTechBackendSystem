from user import User, Learner, Instructor
from course import Course
from enrollment import Enrollment

class SLTechBackend:
    def __init__(self):
        self.users = {}      # userid -> User / Learner / Instructor
        self.courses = {}    # courseno -> Course

    # ---- USERS ----
    def add_learner(self, fullname, email, password):
        l = Learner(fullname, email, password)
        self.users[l.userid] = l
        return l

    def add_instructor(self, fullname, email, password):
        i = Instructor(fullname, email, password)
        self.users[i.userid] = i
        return i

    # ---- COURSES ----
    def add_course(self, courseno, coursename, credits):
        c = Course(courseno, coursename, credits)
        self.courses[courseno] = c
        return c

    # ---- ENROLLMENT ----
    def enroll(self, learner_id, courseno):
        learner = self.users.get(learner_id)
        course = self.courses.get(courseno)

        if learner is None or course is None:
            return "Invalid learner ID or course number."
        return learner.enroll_course(course)

    def drop(self, learner_id, courseno):
        learner = self.users.get(learner_id)
        course = self.courses.get(courseno)

        if learner is None or course is None:
            return "Invalid learner ID or course number."
        return learner.drop_course(course)

    # ---- GETTERS ----
    def get_learner_courses(self, learner_id):
        learner = self.users.get(learner_id)
        if learner is None:
            return None
        return learner.courses

    def get_course_learners(self, courseno):
        course = self.courses.get(courseno)
        if course is None:
            return None
        return course.learners