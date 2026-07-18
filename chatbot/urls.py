from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),    # Handles http://127.0.0.1:8000/
    path('chat/', views.chat_view, name='chat'), # Handles /api/chat/ 
]