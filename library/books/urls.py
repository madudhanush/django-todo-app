from django.urls import path
from . import views
urlpatterns=[path('books/',views.booklist),
             path('books/<int:pk>/',views.eachbook),
             path('login/', views.logininfo, name='logininfo'),
    path('logout/', views.logout1,),

             ]