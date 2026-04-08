from django.urls import path
from .views import menu_view, chatbot

urlpatterns = [
    path('', menu_view),
    path('chat/', chatbot),
]