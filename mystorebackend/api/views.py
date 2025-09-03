from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.viewsets import ViewSet,ModelViewSet
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .models import *
from .serializers import *

# Create your views here.


# class ProductView(APIView):
#     def get(self,request,*args,**kwargs):
#         qs=Product.objects.all()
#         serializer=ProductSerializer(qs,many=True)
#         return Response(data=serializer.data)
    
#     def post(self,request,*args,**kwargs):
#         serializer=ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             print(serializer.validated_data)
#             Product.objects.create(**serializer.validated_data)
#             return Response(data=serializer.data)
#         else:
#             return Response(data=serializer.errors)


# class ProductDetailView(APIView):

#     def get(self,request,*args,**kwargs):
#         id=kwargs.get('id')
#         qs=Product.objects.get(id=id)
#         serializer=ProductSerializer(qs)
#         return Response(data=serializer.data)
    

#     def post(self,request,*args,**kwargs):
#         return Response(data="Product Detail Post View")
    

#     def put(self,request,*args,**kwargs):
    
#         serializer=ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             id=kwargs.get('id')
#             qs=Product.objects.filter(id=id).update(**request.data)

#             return Response(data=serializer.data)
#         else:
#             return Response(data=serializer.errors)

#     def delete(self,request,*args,**kwargs):
#         id=kwargs.get('id')
#         Product.objects.get(id=id).delete()
#         return Response(data="Product Deleted Successfully")

# class ProductViewSet(ViewSet):
#     def list(self,request,*args,**kwargs):
#         qs=Product.objects.all()
#         serializer=ProductSerializer(qs,many=True)
#         return Response(data=serializer.data)
#     def create(self,request,*args,**kwargs):
#         serializer=ProductSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(data=serializer.data)
#         else:
#             return Response(data=serializer.errors)
#     def retrieve(self,request,*args,**kwargs):                 ##get perticular data
#         id=kwargs.get('pk')
#         qs=Product.objects.get(id=id)
#         serializer=ProductSerializer(qs)
#         return Response(data=serializer.data)

#     def destroy(self,request,*args,**kwargs):
#         id=kwargs.get('pk')
#         Product.objects.get(id=id).delete()
#         return Response(data='Product deleted Succesffulyy')
    
#     def update(self,request,*args,**kwargs):
#         id=kwargs.get('pk')
#         obj=Product.objects.get(id=id)

#         serializer=ProductSerializer(data=request.data,isinstance=obj)

#         if serializer.is_valid():
#             serializer.save()

#             return Response(data=serializer.data)
#         else:
#             return Response(data=serializer.errors)
    
#     @action(methods=['get'],detail=False)
#     def categories(self,request,*args,**kwargs):
#         qs=Product.objects.values_list('category',flat=True).distinct()
#         return Response(data=qs)
    

# class UserViewset(ViewSet):
#     def create(self,request,*args,**kwargs):
#         serializer=UserSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(data=serializer.data)
#         else:
#             return Response(data=serializer.errors)

class ProductModelViewSet(ModelViewSet):
    serializer_class=PrdouctModelSerializer
    queryset=Product.objects.all()
    authentication_classes={BasicAuthentication}
    permission_classes=[IsAuthenticated]

    @action(methods=['get'],detail=False)
    def categories(self,request,*args,**kwargs):
        qs=Product.objects.values_list('category',flat=True).distinct()
        return Response(data=qs)
    
    @action(methods=['POST'],detail=True)
    def add_to_cart(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        user=request.user
        item=Product.objects.get(id=id)

        user.cart_set.create(product=item)
        return Response(data="Product added to cart")
    
    @action(methods=['POST'], detail=True)
    def add_review(self, request, pk=None, *args, **kwargs):   # ✅ accept pk
        user = request.user
        product = self.get_object()   # ✅ cleaner way, auto gets object by pk
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(product=product, user=user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(methods=['GET'],detail=True)
    def get_review(self,request,*args,**kwargs):
        pid=kwargs.get('pk')
        product=self.queryset.get(id=pid)
        reviews=Reviews.objects.filter(product=product)
        ser=ReviewSerializer(reviews,many=True)
        return Response(data=ser.data,status=status.HTTP_200_OK)

# class CartViewSet(APIView):
#     authentication_classes=[BasicAuthentication]
#     permission_classes=[IsAuthenticated]
#     def post(self,request,*args,**kwargs):
#         id=kwargs.get('pk')
#         user=request.user
#         item=Product.objects.create(user=user,product=item)
#         return Response(data="Product removed from cart")

class CartView(ModelViewSet):
    authentication_classes=[BasicAuthentication]
    permission_classes=[IsAuthenticated]
    serializer_class=CartSerializer
    queryset=Cart.objects.all()
    def list(self, request, *args, **kwargs):
        user=request.user
        carts=self.queryset.filter(user=user)
        ser=self.serializer_class(carts,many=True)
        return Response(data=ser.data,status=status.HTTP_201_CREATED)
    
class ReviewView(APIView):
    def delete(self, request, *args, **kwargs):
        rid = kwargs.get('id')
        review = Reviews.objects.filter(id=rid).first()
        if not review:
            return Response({'error': 'Review not found'}, status=status.HTTP_404_NOT_FOUND)
        review.delete()
        return Response({'msg': 'deleted'}, status=status.HTTP_200_OK)


class UserModelViewset(ModelViewSet):
    serializer_class=UserSerializer
    queryset=User.objects.all()    


