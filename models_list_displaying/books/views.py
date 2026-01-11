from django.shortcuts import render
from books.models import Book
from django.http import HttpResponse
from django.core.paginator import Paginator
from datetime import datetime



def books_view(request):
    template = 'books/books_list.html'

    books = Book.objects.all().order_by('pub_date', 'name')
    
    context = {
        'books': books,
    }
    return render(request, template, context)


def books_by_date(request, pub_date):
    template = 'books/books_by_date.html'

    pub_date = datetime.strptime(pub_date, '%Y-%m-%d').date()
    books = Book.objects.filter(pub_date=pub_date)
    all_dates = list(Book.objects.dates('pub_date', 'day', order='ASC'))

    current_index = all_dates.index(pub_date)
    prev_date = all_dates[current_index - 1] if current_index > 0 else None
    next_date = all_dates[current_index + 1] if current_index < len(all_dates) - 1 else None

    context = {
        'books': books,
        'current_date': pub_date,
        'prev_date': prev_date,
        'next_date': next_date,
        'all_dates': all_dates,
    }
    return render(request, template, context)
