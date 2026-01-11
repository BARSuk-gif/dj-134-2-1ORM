# coding=utf-8

from django.db import models


class Book(models.Model):
    name = models.CharField(u'Название', max_length=64)
    author = models.CharField(u'Автор', max_length=64)
    pub_date = models.DateField(u'Дата публикации')

    def __str__(self):
        return self.name + " " + self.author
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('books_by_date', args=[self.pub_date.strftime('%Y-%m-%d')])
        
