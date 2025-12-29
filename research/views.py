from django.shortcuts import render, get_object_or_404
from .models import Topic

def base(request):
    return render(request, 'base.html')

def home(request):
    topics = Topic.objects.all() 
    return render(request, 'home.html', {'topics': topics})

def detail(request, topic_id):
    topic = get_object_or_404(Topic, pk=topic_id)
    return render(request, 'detail.html', {'topic': topic})

def welcome(request):
    return render(request, 'welcome.html')