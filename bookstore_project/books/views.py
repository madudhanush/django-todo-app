from django.shortcuts import render
import json
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotFound
from django.forms.models import model_to_dict
from .models import Book
from django.views.decorators.csrf import csrf_exempt
# List all books or create a new one
@csrf_exempt
def book_list(request):
    if request.method == 'GET':
        books = Book.objects.all()
        books_data = [model_to_dict(book) for book in books]
        return JsonResponse(books_data, safe=False, status=200)

    elif request.method == 'POST':
        try:
            data = json.loads(request.body)
            title = data['title']
            author = data['author']
            price = data['price']
            inventory = data.get('inventory', None)

            book = Book.objects.create(title=title, author=author, price=price, inventory=inventory)
            return JsonResponse(model_to_dict(book), status=201)
        except (KeyError, json.JSONDecodeError):
            return HttpResponseBadRequest("Missing or invalid data.")
        # Retrieve, update, or delete a single book
@csrf_exempt
def book_detail(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return HttpResponseNotFound("Book not found.")

    if request.method == 'GET':
        return JsonResponse(model_to_dict(book), status=200)

    elif request.method == 'PUT':
        try:
            data = json.loads(request.body)
            book.title = data.get('title', book.title)
            book.author = data.get('author', book.author)
            book.price = data.get('price', book.price)
            book.inventory = data.get('inventory', book.inventory)
            book.save()
            return JsonResponse(model_to_dict(book), status=200)
        except json.JSONDecodeError:
            return HttpResponseBadRequest("Invalid JSON.")

    elif request.method == 'DELETE':
        book.delete()
        return JsonResponse({'message': 'Book deleted successfully.'}, status=204)
