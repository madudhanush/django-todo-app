import json
from django.shortcuts import render, redirect
from .models import Book
from django.forms.models import model_to_dict
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotFound
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def logininfo(request):
    if request.method == 'GET':
        return render(request, 'first.html')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')  # ✅ fixed from 'request' to 'password'

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('booklist')  # ✅ assumes 'booklist' is named in urls.py
        else:
            return JsonResponse({'message': 'Username or password is incorrect!'}, status=401)

def logout1(request):
    if request.user.is_authenticated:
        logout(request)
        return JsonResponse({'message': 'Logged out successfully'})
    else:
        return JsonResponse({'message': 'No user is logged in'}, status=400)

@csrf_exempt
def booklist(request):
    try:
        if request.method == 'GET':
            books = Book.objects.all()
            data = [model_to_dict(book) for book in books]
            return JsonResponse(data, safe=False, status=200)

        elif request.method == 'POST':  # ✅ corrected case from 'post' to 'POST'
            data = json.loads(request.body)
            book = Book.objects.create(
                name=data['name'],
                author=data['author'],
                price=data['price']
            )
            return JsonResponse(model_to_dict(book), status=201)

        else:
            return JsonResponse({'message': 'Method not allowed'}, status=405)

    except (KeyError, json.JSONDecodeError):
        return JsonResponse({'message': 'Bad request!'}, status=400)

@csrf_exempt
def eachbook(request, pk):
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return HttpResponseNotFound("Book not found!")

    if request.method == 'GET':
        return JsonResponse(model_to_dict(book), status=200)

    elif request.method == 'DELETE':
        book.delete()
        return JsonResponse({'message': 'Book deleted successfully!'}, status=200)

    else:
        return JsonResponse({'message': 'Method not allowed'}, status=405)