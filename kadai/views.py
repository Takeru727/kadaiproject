from django.shortcuts import render
from .models import Student, Score, Subject
from django.core.mail import send_mail
from django.conf import settings

# ---------- トップページ ----------
def home(request):
    students = Student.objects.all()
    subjects = Subject.objects.all()
    return render(request, 'home.html', {
        'students': students,
        'subjects': subjects
    })

# ---------- 学生登録 ----------
def student_add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        student_number = request.POST.get("student_number")

        Student.objects.create(
            name=name,
            student_number=student_number
        )
        return render(request, 'student_add.html', {
            'message': '登録が完了しました！'
        })

    return render(request, 'student_add.html')

# ---------- 得点登録 ----------
def score_add(request):
    students = Student.objects.all()
    subjects = Subject.objects.all()

    if request.method == "POST":
        student_id = request.POST.get("student")
        subject_id = request.POST.get("subject")
        score_value = request.POST.get("score")

        student = Student.objects.get(id=student_id)
        subject = Subject.objects.get(id=subject_id)

        Score.objects.create(
            student=student,
            subject=subject,
            score=score_value
        )

        return render(request, 'score_add.html', {
            'students': students,
            'subjects': subjects,
            'message': '得点が登録されました！'
        })

    return render(request, 'score_add.html', {
        'students': students,
        'subjects': subjects
    })

# ---------- 学生別得点 ----------
def score_student(request, student_id):
    student = Student.objects.get(id=student_id)
    scores = Score.objects.filter(student=student)
    return render(request, 'score_student.html', {
        'student': student,
        'scores': scores
    })

# ---------- 科目別得点 ----------
def score_subject(request, subject_id):
    subject = Subject.objects.get(id=subject_id)
    scores = Score.objects.filter(subject=subject)
    return render(request, 'score_subject.html', {
        'subject': subject,
        'scores': scores
    })

# ---------- 問い合わせ ----------
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        full_message = f"送信者: {name}\nメール: {email}\n\n内容:\n{message}"

        send_mail(
            subject=f"問い合わせ: {name}",
            message=full_message,
            from_email=email,
            recipient_list=[settings.EMAIL_HOST_USER],
        )

        return render(request, 'contact.html', {
            'message': '問い合わせを送信しました！'
        })

    return render(request, 'contact.html')
