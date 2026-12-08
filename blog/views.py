
from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.urls import reverse

def index(request):
    return render(request,'blog/index.html')
def detail(request,post_id):
    return render(request,'blog/detail.html')
def old_url_redirect(request):
    return redirect(reverse("blog:new_urls"))

def new_url_redirect(request):
    return HttpResponse("Hi How are u?")
