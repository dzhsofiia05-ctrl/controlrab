from django.urls import path
from .views import TodoAPIView
urlpatterns = [
    path('api/todos/', TodoAPIView.as_view(), name='todo-list'),
    path('api/todos/<int:pk>/', TodoAPIView.as_view(), name='todo-detail'),
    path('api/todos/create/', TodoAPIView.as_view(), name='todo-create'),
    path('api/todos/<int:pk>/update/', TodoAPIView.as_view(), name='todo-update'),
    path('api/todos/<int:pk>/delete/', TodoAPIView.as_view(), name='todo-delete'),

]