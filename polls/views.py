from django.shortcuts import render
from django.http import HttpResponse
from .models import Poll

# Create your views here.
def home(request):
    polls = Poll.objects.all()
    output = ', '.join([poll.title for poll in polls])
    return HttpResponse(f"PollForge backend is running! Polls: {output}")
