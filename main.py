from sltech_backend import SLTechBackend

backend = SLTechBackend()

def main():
    while True:
        print("\n=== SLTech Menu ===")
        print("1. Add Learner")
        print("2. Add Instructor")
        print("3. Add Course")
        print("4. Enroll Learner in Course")
        print("5. Show All Users")
        print("6. Show All Courses")
        print("0. Exit")

        choice = input("Enter choice: ")

        # ---------------------------
        # 1. Add Learner
        # ---------------------------
        if choice == "1":
            fullname = input("Full name: ")
            email = input("Email: ")
            password = input("Password: ")

            learner = backend.add_learner(fullname, email, password)
            print(f"Learner created: {learner.userid} - {learner.fullname}")

        # ---------------------------
        # 2. Add Instructor
        # ---------------------------
        elif choice == "2":
            fullname = input("Full name: ")
            email = input("Email: ")
            password = input("Password: ")

            inst = backend.add_instructor(fullname, email, password)
            print(f"Instructor created: {inst.userid} - {inst.fullname}")

        # ---------------------------
        # 3. Add Course
        # ---------------------------
        elif choice == "3":
            courseno = input("Course number (e.g., CSC101): ")
            name = input("Course name: ")
            credits = int(input("Credits: "))

            course = backend.add_course(courseno, name, credits)
            print(f"Course added: {course.courseno} - {course.coursename}")

        # ---------------------------
        # 4. Enroll Learner
        # ---------------------------
        elif choice == "4":
            learner_id = int(input("Learner ID: "))
            courseno = input("Course number: ")

            msg = backend.enroll(learner_id, courseno)
            print(msg)

        # ---------------------------
        # 5. Show all users
        # ---------------------------
        elif choice == "5":
            print("\nUsers:")
            for uid, user in backend.users.items():
                print(f"{uid} | {user.usertype} | {user.fullname}")

        # ---------------------------
        # 6. Show all courses
        # ---------------------------
        elif choice == "6":
            print("\nCourses:")
            for cno, course in backend.courses.items():
                print(f"{cno} - {course.coursename} ({course.credits} credits)")

        # ---------------------------
        # EXIT
        # ---------------------------
        elif choice == "0":
            print("Goodbye.")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()