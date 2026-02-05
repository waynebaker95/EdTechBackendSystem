from course import Course
from user import User, Learner, Instructor

c1 = Course("CSC101", "Intro to CS", 4)
c2 = Course("MATH200", "Algebra II", 3)

l = Learner("Sarah Jones", "sarah@example.com", "secret")
i = Instructor("Dr. Brown", "brown@example.com", "teach123")

print(l.userid, l.fullname)
print(i.userid, i.fullname)

print(l.enroll_course(c1))
print(l.enroll_course(c1))
print(l.enroll_course(c2))
print([c.courseno for c in l.courses])

print(i.add_course(c1))
print(i.add_course(c1))
print(i.add_course(c2))
print([c.courseno for c in i.courses])

print(i.remove_course(c1))
print(i.remove_course(c1))
print([c.courseno for c in i.courses])