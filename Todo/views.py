from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Todo
from .serializers import TodoSerializer


class TodoAPIView(APIView):
    def get(self, request):
        todos = Todo.objects.all()
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data, status=status)
    def post(self, request):
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status)
        return Response(serializer.errors, status=status)
    def put(self,request):
        try:
            todo = Todo.objects.get()
        except Todo.DoesNotExist:
            return Response(status=status)
        serializer = TodoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status)
        return Response(serializer.errors, status=status)
    def delete(self, request ):
        try:
            todo = Todo.objects.get()
        except Todo.DoesNotExist:
            return Response(status=status)
        todo.delete()
        return Response(status=status)

