from abc import ABC, abstractmethod
import os

class Visitor(ABC):
    def visit(self, student):
        pass

class Teacher(Visitor):
    def __init__(self, profile: str, credits_to_give: int):
        self.profile=profile.lower()
        self.credits_to_give=credits_to_give
    def visit(self, student):
        if not student.is_active:
            return
        if student.direction=='humanitarian' and self.profile=='natural':
            return
        if student.direction=='natural' and self.profile=='humanitarian':
            return
        student.add_credits(self.credits_to_give)

class Accounting(Visitor):
    def __init__(self, amount: int):
        self.amount=amount
    def visit(self, student):
        if not student.is_active:
            return
        student.add_money(self.amount)

class Parents(Visitor):
    def __init__(self, amount: int):
        self.amount=amount
    def visit(self, student):
        if not student.is_active:
            return
        student.add_money(self.amount)

class HostelManagement(Visitor):
    def __init__(self, cost: int):
        self.cost=cost
    def visit(self, student):
        if not student.is_active:
            return
        if not student.deduct_money(self.cost):
            student.expel("Немає грошей на оплату гуртожитку")

class Canteen(Visitor):
    def __init__(self, cost: int):
        self.cost=cost
    def visit(self, student):
        if not student.is_active:
            return
        if not student.deduct_money(self.cost):
            student.expel("Немає грошей на харчування")

class Student:
    def __init__(self, direction: str, required_credits: int, initial_money: int):
        self.direction=direction.lower().strip()
        self.required_credits=required_credits
        self.money=initial_money
        self.credits=0
        self.is_active=True
        self.expulsion_reason=""
    def accept(self, visitor: Visitor):
        visitor.visit(self)
    def add_money(self, amount: int):
        self.money+=amount
    def deduct_money(self, amount: int)->bool:
        if self.money>=amount:
            self.money-=amount
            return True
        return False
    def add_credits(self, amount: int):
        self.credits+=amount
    def expel(self, reason: str):
        self.is_active=False
        self.expulsion_reason=reason
        print(f"Студента відраховано! Причина: {reason}.")
    def check_graduation(self)->bool:
        if not self.is_active:
            return False
        return self.credits>=self.required_credits
    def print_status(self):
        print(f"Поточний стан студента:\nНапрям: {self.direction}\nКредити: {self.credits}/{self.required_credits}\nБаланс: {self.money} грн\nСтатус: {'Активний' if self.is_active else 'Відрахований'}")
        if not self.is_active:
            print(f"Причина відрахування: {self.expulsion_reason}")

def run_simulation(file_path: str):
    if not os.path.exists(file_path):
        print(f"Файл {file_path} не знайдено.")
        return
    print(f"\nОбробка студента {file_path}")
    with open(file_path, 'r') as f:
        lines=[line.strip() for line in f.readlines() if line.strip()]
    direction=lines[0]
    required_credits=int(lines[1])
    initial_money=int(lines[2])
    student=Student(direction, required_credits, initial_money)
    for step_num, line in enumerate(lines[3:], start=1):
        if not student.is_active:
            break
        parts=line.split()
        command=parts[0].lower()
        visitor=None
        if command=="teach":
            profile=parts[1]
            credits_val=int(parts[2])
            visitor=Teacher(profile, credits_val)
        elif command=="obtain" and parts[1].lower()=="scholarship":
            amount=int(parts[2])
            visitor=Accounting(amount)
        elif command=="obtain" and parts[1].lower()=="parent_money":
            amount=int(parts[2])
            visitor=Parents(amount)
        elif command=="pay" and parts[1].lower()=="hostel":
            cost=int(parts[2])
            visitor=HostelManagement(cost)
        elif command=="pay" and parts[1].lower()=="canteen":
            cost=int(parts[2])
            visitor=Canteen(cost)
        if visitor:
            student.accept(visitor)
    student.print_status()
    if student.check_graduation():
        print(f"Результат: Студент отримав диплом.")
    else:
        print(f"Результат: студент не отримав диплом.")

files=["input01.txt", "input02.txt", "input03.txt", "input04.txt", "input05.txt", "input06.txt", "input07.txt", "input08.txt", "input09.txt", "input10.txt", "input11.txt", "input12.txt", "input13.txt", "input14.txt"]
for f in files:
    run_simulation(f)