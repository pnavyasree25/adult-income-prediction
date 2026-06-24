
from django.contrib import admin
from django.urls import path

from api.views import about, contact, home, predict, model, dataset

urlpatterns = [
    path('', home, name="home_page"),
    path('about/', about, name="about_page"),
    path('contact/', contact, name="contact_page"),
    path('predict/', predict, name="predict_page"),
    path('model/', model, name="model_page"),
    path('dataset/', dataset, name="dataset_page"),
]
