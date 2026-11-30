from django.shortcuts import render
from .models import contact as Contact
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    return render(request,'home.html')

@login_required(login_url='login')
def product(request):
    return render (request,'product.html')

def contact(request):
    if request.method == 'POST':
        name=request.POST['name']
        email=request.POST['email']
        message=request.POST['message']

        data = Contact(name=name,email=email,message=message)
        data.save()
    return render (request,'contact.html')
def about(request):
    return render (request,'about.html')
def login(request):
    return render(request,'login.html')
