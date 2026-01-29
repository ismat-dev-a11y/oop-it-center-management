# Masala nomi
"""
IT Students Management
"""

class Person:
    def __init__(self, name):
        self.name = name

    def get_payment_info(self):
        return "Payment info not available"


class Student(Person):
    def __init__(self, name, course_price, paid_amount):
        super().__init__(name)
        self.course_price = course_price
        self.paid_amount = paid_amount

    def get_payment_info(self):
        if self.paid_amount >= self.course_price:
            return f"{self.name} has fully paid the course ✅"
        else:
            debt = self.course_price - self.paid_amount
            return f"{self.name} has a debt of {debt} so'm ❌"


class Mentor(Person):
    def __init__(self, name, salary, bonus):
        super().__init__(name)
        self.salary = salary
        self.bonus = bonus

    def get_payment_info(self):
        total_salary = self.salary + self.bonus
        return f"{self.name}'s total salary is {total_salary} so'm 💰"


mentor_name = input("Mentor name? ")
salary = int(input("Base salary: "))
bonus = int(input("Bonus: "))

mentor = Mentor(mentor_name, salary, bonus)

student_name = input("Student name? ")
course_price = int(input("Course price? "))
student_money = int(input("Student paid amount? "))

student = Student(student_name, course_price, student_money)

people = [mentor, student]

for person in people:
    print(person.get_payment_info())