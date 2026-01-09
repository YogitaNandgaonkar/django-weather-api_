from django.urls import path
from .views import FetchDataAPI, ClimateDataAPI

urlpatterns = [
    path("fetch/", FetchDataAPI.as_view()),
    path("data/", ClimateDataAPI.as_view()),
]