from django.shortcuts import render
from django.http import HttpResponse
from slide.models import Slide
from team.models import Team


# Create your views here.
def index(request):
    slides = Slide.objects.all()
    team_members = Team.objects.all()
    return render(
        request, "index.html", {"slides": slides, "team_members": team_members}
    )
