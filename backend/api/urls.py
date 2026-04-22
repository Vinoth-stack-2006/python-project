from django.urls import path
from .views import (
    RegisterView, LoginView,
    TaskCreateView, TaskListView,
    TaskUpdateView, TaskDeleteView
)
urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),

    path('tasks/', TaskListView.as_view()),
    path('tasks/create/', TaskCreateView.as_view()),
    path('tasks/update/<int:pk>/', TaskUpdateView.as_view()),
    path('tasks/<int:pk>/', TaskDeleteView.as_view()),  # ✅ FIXED
]