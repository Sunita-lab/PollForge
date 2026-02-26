from django.shortcuts import render
from django.http import HttpResponse
from .models import Option, Poll

# Create your views here.
def home(request):
    polls = Poll.objects.all()
    output = ', '.join([poll.title for poll in polls])
    return HttpResponse(f"PollForge backend is running! Polls: {output}")

def poll_detail(request, poll_id):
    try:
        poll = Poll.objects.get(id=poll_id)
        options = poll.options.all()
        options_output = ', '.join([option.text for option in options])
        return render(request,"polls/poll_detail.html",{
                      "poll":poll,
                       "options":options
                        })
    except Poll.DoesNotExist:
        return HttpResponse("Poll not found", status=404)

from django.shortcuts import get_object_or_404, redirect

def vote(request, poll_id, option_id):
    poll = get_object_or_404(Poll, id=poll_id)
    option = get_object_or_404(Option, id=option_id, poll=poll)
    option.votes += 1
    option.save()
    return HttpResponse(f"Voted for option: {option.text} in poll: {poll.title}. Total votes: {option.votes}")

def vote(request, poll_id, option_id):
    poll = get_object_or_404(Poll, id=poll_id)
    option = get_object_or_404(Option, id=option_id, poll=poll)
    option.votes += 1
    option.save()
    return redirect('poll_detail', poll_id=poll.id)

def create_poll(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        poll = Poll.objects.create(title=title, description=description)

        return redirect("add_options", poll_id=poll.id)

    return render(request, "polls/create_poll.html")

def add_options(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)

    if request.method == "POST":
        options = [
            request.POST.get("option1"),
            request.POST.get("option2"),
            request.POST.get("option3"),
            request.POST.get("option4"),
        ]

        for text in options:
            if text:
                Option.objects.create(poll=poll, text=text)

        return redirect("poll_detail", poll_id=poll.id)

    return render(request, "polls/add_options.html", {"poll": poll})

def results(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    options = poll.options.all()

    return render(request, "polls/results.html", {
        "poll": poll,
        "options": options
    })