from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_number = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.student_number} - {self.name}"


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Score(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    score = models.IntegerField()

    def __str__(self):
        return f"{self.student} / {self.subject} : {self.score}"
