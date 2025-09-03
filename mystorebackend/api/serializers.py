from rest_framework import serializers
from .models import *
from django.contrib.auth.models import User



# class ProductSerializer(serializers.Serializer):

#     id=serializers.IntegerField(read_only=True)
#     name=serializers.CharField(max_length=200)
#     price=serializers.IntegerField()
#     description=serializers.CharField(max_length=500)
#     category=serializers.CharField(max_length=150)
#     image=serializers.ImageField(required=False,default=None)


class PrdouctModelSerializer(serializers.ModelSerializer):
    avg_raiting=serializers.CharField(read_only=True)
    review_count=serializers.CharField(read_only=True)
    class Meta:
        model=Product
        fields='__all__'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['first_name','last_name','email','username','password']    

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)    


class CartSerializer(serializers.ModelSerializer):
    id=serializers.IntegerField(read_only=True)
    user=serializers.CharField(read_only=True)
    product=serializers.CharField(read_only=True)
    date=serializers.CharField(read_only=True)


    class Meta:
        model=Cart
        fields="__all__"

class ReviewSerializer(serializers.ModelSerializer):
    user=serializers.CharField(read_only=True)
    product=serializers.CharField(read_only=True)
    date=serializers.CharField(read_only=True)
    class Meta:
        model=Reviews
        fields="__all__"
