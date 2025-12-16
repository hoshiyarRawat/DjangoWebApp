from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

# Create your views here.

# def index(request):
#     return HttpResponse("Hello, world. You're at the challenges index.")

# def february(request):
#     return HttpResponse("Hello,Feb.")

monthly_challanges = {
    "january": "Eat no meat for the entire month",
    "feb": "Walk for at least 20 minutes every day",
    "march": "Learn Django for at least 20 minutes every day",
    "april": "aprial Learn Django for at least 20 minutes every day",
    "may": "Learn Django for at least 20 minutes every day",
    "june": "Learn Django for at least 20 minutes every day",
    "july": "Learn Django for at least 20 minutes every day",
    "august": "Learn Django for at least 20 minutes every day",
    "september": "Learn Django for at least 20 minutes every day",
    "october": "Learn Django for at least 20 minutes every day",
    "november": "Learn Django for at least 20 minutes every day",
    "december": None,
}

def index(request):
    months = list(monthly_challanges.keys())
    # response_data = "<ul>"
    # for month in months:
    #     month_path = reverse("month-challenge", args=[month])
    #     response_data += f'<li><a href="{month_path}">{month.capitalize()}</a></li>'
    # response_data += "</ul>"
    response_data = render(request, "challenges/index.html", {"months": months})
    return HttpResponse(response_data)

def monthly_challange_by_number(request, month):
    months = list(monthly_challanges.keys())
    redirect_month = months[month]
    print("Redirected Month - ", redirect_month)
    redirect_path = reverse("month-challenge", args=[redirect_month])
    print("Redirect Path - ", redirect_path)
    return HttpResponseRedirect(redirect_path)

def monthly_challange(request, month):

    try:
        print(month)
        challange_text = monthly_challanges[month]
        response_data = render(request, "challenges/challenge.html", {
            "month_name": month,
            "challenge_text": challange_text})
        print(challange_text)
        return HttpResponse(response_data)
    except:
        response_data = render(request, "404.html")
        return HttpResponseNotFound(response_data)


