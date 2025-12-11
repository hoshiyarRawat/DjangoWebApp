from django.urls import path
from . import views

urlpatterns = [
    # Define your URL patterns here
    # path('january', index, name='index'),
    # path('february', february, name='february'),
    path("", views.index, name="index"),
    path("<int:month>", views.monthly_challange_by_number, name="month-challenge-by-number"),
    path("<str:month>", views.monthly_challange, name="month-challenge"),

]

