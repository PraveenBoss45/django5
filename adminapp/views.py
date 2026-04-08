from django.shortcuts import render, redirect
from .forms import UserForm1
import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from django.contrib.auth.hashers import make_password, check_password
from .models import Useraccount


def adminapphomepage(request):
    return render(request, 'adminapp/projecthomepage.html')


def printer(request):
    a1 = {}
    if request.method == 'POST':
        user_input = request.POST.get('klu')
        a1 = {'klu': user_input}
    return render(request, 'adminapp/printer.html', a1)


def timetable(request):
    return render(request, 'adminapp/timetable.html')


def time1(request):
    context = {}
    if request.method == 'POST':
        klu = request.POST.get('klu')
        context['klu'] = klu

        if klu:
            try:
                timezone = ZoneInfo(klu)
                context['current_time'] = datetime.datetime.now(timezone)
            except ZoneInfoNotFoundError:
                context['error'] = 'Enter a valid timezone, for example Asia/Kolkata.'

    return render(request, 'adminapp/time1.html', context)


def signup(request):
    if request.method == 'POST':
        form = UserForm1(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect('adminapphomepage')
    else:
        form = UserForm1()

    return render(request, 'adminapp/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = Useraccount.objects.get(email=email)
            if check_password(password, user.password):
                request.session['email'] = user.email
                request.session['role'] = user.role
                
                if user.role == 'employer':
                    return redirect('employerapphomepage')
                elif user.role == 'jobseeker':
                    return redirect('jobseekerhomepage')
                else:
                    return redirect('adminapphomepage')
            else:
                return render(request, 'adminapp/login.html', {'error': 'Invalid email or password'})
        except Useraccount.DoesNotExist:
            return render(request, 'adminapp/login.html', {'error': 'Invalid email or password'})
            
    return render(request, 'adminapp/login.html')

def logout_view(request):
    if 'email' in request.session:
        request.session.flush()
    return redirect('login')


from .forms import *
from django.core.mail import send_mail
def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save()
            send_mail(
                subject="Feedback Submitted Successfully",
                message=(
                    f"Dear {feedback.student_name},\n\n"
                    "Thank you for submitting feedback "
                    "for your course at KL University.\n\n"
                    "Your response has been recorded successfully. - This is just a sample from PFSD Class on 23.3.26"
                ),
                from_email='kumarpraveengupta345@gmail.com',
                recipient_list=[feedback.student_email],
                fail_silently=False
            )
            return render(request,"adminapp/success.html")
    else:
        form = FeedbackForm()
    return render(request,"adminapp/feedback_form.html",{"form": form})
