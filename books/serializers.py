from rest_framework import serializers
from .models import *



class Bookserializer(serializers.Serializer):
    class Meta:
        models = Book
        fields = "__all__"
        read_only_fileds = ["user"]




class CategorySerializer(serializers.Serializer):
    class Meta:
        models = Category
        fields = "__all__"
        

