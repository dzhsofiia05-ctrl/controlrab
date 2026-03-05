from django.db import models
from django.utils import timezone


class CategoryTodo(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=155, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Тип"
        verbose_name_plural = "Типы"


class Todo(models.Model):
    title = models.CharField(max_length=155, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    is_done = models.BooleanField(default=False, verbose_name='Выполнено')
    priority = models.CharField(max_length=30, verbose_name='Приоритет')
    due_date = models.DateTimeField(verbose_name='Дата выполнения')
    category = models.ForeignKey(CategoryTodo, on_delete=models.CASCADE,name='todos')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Тодос'
        verbose_name_plural = 'Тодосы'


