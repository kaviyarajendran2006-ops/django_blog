from  .models import Comment
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from blogs.models import  Category , Comment
#from blogs.models import Blog
from .models import Blog
from django.db.models import Q

# Create your views here.

def posts_by_category(request,category_id):
    posts = Blog.objects.filter(status = 'Published',category=category_id)
    #category1 = Blog.objects.all() 
    try:  
        category = Category.objects.get(pk = category_id)

    except:
        return render (request,'404.html')   
    
    # category = Category.objects.get(kp=category_id)
    #category = get_object_or_404(category,pk=category_id)

    context = {
        'posts':posts,  
        'category ':category ,
        
    }
    return render(request,'posts_by_category.html',context)


def blogs(request,slug):
    single_blog = get_object_or_404(Blog,slug=slug,status='Published')
    #comments
    comments = Comment.objects.filter(blog=single_blog)
    
    context = {
        'single_blog':single_blog,
        'comments':comments ,
    }
    return render(request,'blogs.html',context)


def search(request):   
    keyword = request.GET.get('keyword')
    blogs = Blog.objects.filter(Q(title__icontains=keyword) | Q(short_description__icontains=keyword) | Q(blog_body__icontains=keyword),status='Published')
    #print('keyword=>',blogs)
    context={
        'blogs':blogs,
        'keyword':keyword,
    }
    
    return render(request,'search.html',context)





