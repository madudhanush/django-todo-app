from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
@api_view(['GET','POST'])
def home(request):
    if request.method=='GET':
        return Response("this is completed")
    elif request.method=='POST':
        return Response('this is also done',status=status.HTTP_200_OK)
    