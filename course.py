class Course:
    message = ""
    def __init__(self, courseno, coursename, credits):
        self.courseno = courseno
        self.coursename = coursename
        self.credits = credits
        self.learners = []

    def add_learner(self, learner_id):
        """Add a learner if not already enrolled."""
        if learner_id not in self.learners:
            self.learners.append(learner_id)
            return f"{learner_id} add to {self.courseno}"
        else:
            return f"{learner_id} is all ready enrolled in {self.courseno}"

    def remove_learner(self, learner_id):
        if learner_id in self.learners:
            self.learners.remove(learner_id)
            return f"{learner_id} removed from {self.courseno}"
        else:
            return f"{learner_id} is not enrolled in {self.courseno}"

    def display_courseinfo(self):
        return f"{self.courseno} - {self.coursename} ({self.credits} credits). Learners: {self.learners}"





