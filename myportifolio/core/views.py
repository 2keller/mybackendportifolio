from django.shortcuts import render
from django.http import HttpResponse
from .models import me, Contact, projects, resume        

# Create your views here.
def MeDetailview(request):
    me_instance = me.objects.all()
    return render(request, 'me_detail.html', {'me': me_instance})
