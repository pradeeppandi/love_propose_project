from django.shortcuts import render
from django.http import JsonResponse
from .models import LoveLock

def lock_screen(request):
    return render(request, "lock.html")

def unlock_heart(request):
    if request.method == "POST":
        year = request.POST.get("year")
        #correct_year = LoveLock.objects.first().correct_birth_year


        if year == "2001":
            return JsonResponse({"status": "success"})
        return JsonResponse({"status": "fail"})

def bts_page(request):
    return render(request, "bts.html")

def jin_page(request):
    return render(request, "jin.html")

def strength_page(request):
    return render(request, "strength.html")

def proposal_page(request):
    return render(request, "proposal.html")




