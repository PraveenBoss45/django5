from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password, make_password

from adminapp.forms import UserForm1
from adminapp.models import Useraccount

from .models import Employerdetails


def employerapphomepage(request):
    return render(request, 'employerapp/employerhomepage.html')


def crudfunction(request):
    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {
        'employees': employees
    })


def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST['empid']
        empname = request.POST['empname']
        emploc = request.POST['emploc']
        empphone = request.POST['empphone']
        empemail = request.POST['empemail']

        Employerdetails.objects.create(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empphone=empphone,
            empemail=empemail,
        )
        return redirect('crudfunction')

    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {
        'employees': employees
    })


def read_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None

    if request.method == 'POST':
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdetails.objects.filter(empid=read_empid).first()

    return render(request, 'employerapp/crud.html', {
        'employees': employees,
        'selected_emp': selected_emp
    })


def update_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None
    message = None

    if request.method == 'POST':
        empid = request.POST.get('empid')
        selected_emp = Employerdetails.objects.filter(empid=empid).first()

        if "update" in request.POST and selected_emp:
            selected_emp.empname = request.POST.get("empname")
            selected_emp.emploc = request.POST.get("emploc")
            selected_emp.empphone = request.POST.get("empphone")
            selected_emp.empemail = request.POST.get("empemail")
            selected_emp.save()
            message = "Employee updated successfully"

    return render(request, "employerapp/crud.html", {
        'employees': employees,
        'update_emp': selected_emp,
        'update_msg': message
    })


def delete_employee(request):
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    employees = Employerdetails.objects.all()

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "delete_msg": message
    })


def signup(request):
    if request.method == 'POST':
        form = UserForm1(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = UserForm1()

    return render(request, 'adminapp/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = Useraccount.objects.filter(email=email, role='employer').first()

        if user and check_password(password, user.password):
            request.session['email'] = user.email
            request.session['role'] = user.role
            return redirect('employerapphomepage')

        return render(request, 'adminapp/login.html', {
            'error': 'Invalid email or password'
        })

    return render(request, 'adminapp/login.html')
