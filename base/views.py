from django.shortcuts import redirect, render
from .models import Course, Student
from django.http import HttpResponse
from django.contrib import messages

def show(request):
    data= Student.objects.filter(isdelete=False)
    return render(request, 'home.html', {'a': data})

def form(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        if name:
            student = Student(
                name=name, 
                contact=contact, 
                email=email, 
                message=message
            )
            if contact.isdigit()==False:
                messages.error(request, 'Contact number must be numeric')
                return redirect('form')
            student.save()
            return HttpResponse("Form submitted successfully!")
        else:
            return HttpResponse("Error: Name field is required.", status=400)
            
    return render(request, 'form.html')

def delete_data(request, id):
    student = Student.objects.get(id=id)
    
    if request.method == 'POST':
        student.isdelete = True
        student.save()
        messages.success(request, 'Data deleted successfully!')
        return redirect('home')
    
    return render(request, 'delete_confirmation.html', {'student': student})



def recycle_bin(request):
    data=Student.objects.filter(isdelete=True)
    return render(request, 'recycle_bin.html', {'a': data})


def restore_data(request, id):
    student = Student.objects.get(id=id)
    student.isdelete = False
    student.save()
    messages.success(request, 'Data restored successfully!')
    return redirect('home')



def edit_data(request, id):
    student = Student.objects.get(id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.contact = request.POST.get('contact')
        student.email = request.POST.get('email')
        student.message = request.POST.get('message')
        student.save()
        messages.success(request, 'Data updated successfully!')
        return redirect('home')
    return render(request, 'edit.html', {'student': student})

   

