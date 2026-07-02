from django.shortcuts import render
from .models import Article
# Create your views here.


def blog(request):
    articles= Article.objects.all()
    return render(request,'blog.html',contact={'articles':articles})

def blog_detail(request,id):
    article=Article.objects.get(id=id)
    return render(request,'blog_detail.html',contact={'article':article})


def example(request):
    # name="Miri"
    users=[
        {'name':'Miri','age':26,'job':'Software Developer'},
        {'name':'Celal','age':27,'job':'Software Developer'},
        {'name':'Seyran','age':25,'job':'Software Developer'},
        {'name':'Azer','age':28,'job':'Software Developer'},
    ]
    return render(request,'example.html',contact={'users':users})
