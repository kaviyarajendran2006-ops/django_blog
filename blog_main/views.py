from django.http import HttpResponse
from django.shortcuts import render
from blog_main.forms import RegistrationForm
from blogs.models import Category
from blogs.models import Blog
from assignments.models import About
from django.shortcuts import redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth


def home(request):  
   
    featured_posts = Blog.objects.filter(is_featured=True).order_by('updated_at')  
    posts = Blog.objects.filter(is_featured=False,status='Published')    
    #print(posts)
    try:  
        about = About.objects.get()
    except:  
        about = None
    context = {
        
        'featured_posts':featured_posts,
        'posts':posts,
        'about':about,
    }
    return render(request,'home.html',context)



def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
        else:
            print(form.errors)
        
    else: 
        form = RegistrationForm()
    context={
        'form':form,  
    }
    return render(request,'register.html',context)

'''
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
        else:
            print(form.errors)
    else:
        form = RegistrationForm()
    context = {
        'form': form,
    }
    return render(request, 'register.html', context)

'''



def login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = auth.authenticate(username=username,  password=password) # this line is like data DB query
            if user is not None:
                auth.login(request, user)
                return redirect('dashboard')
            
            
    form = AuthenticationForm()
    context = {
        'form': form,
    }
    return render(request, 'login.html', context)



def logout(request):
    auth.logout(request)
    return redirect('home')



