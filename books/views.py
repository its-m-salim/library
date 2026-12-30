from django.shortcuts import render
from .serializers import *
from rest_framework import generics
from .models import *
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .permission import *
# Create your views here.



class BookList(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = Bookserializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]


    filterset_fields = ["category", "author"]
    search_fields = ["author", "title", "description"]
    ordering_fields = ["price"]

    def get_queryset(self):
        return Book.objects.filter(status = "not_avialible")




class CategoryList(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated, IsAdminUser]
    serializer_class = CategorySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    search_fields = ["name"]
    ordering_fields = ["created_at"]    






class BookDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes  = [IsOwnerOrReadOnly, IsAuthenticated]
    