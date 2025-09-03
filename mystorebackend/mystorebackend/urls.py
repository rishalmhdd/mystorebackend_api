"""
URL configuration for mystorebackend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from api.views import *
from rest_framework.routers import DefaultRouter



router=DefaultRouter()


router.register('api/products',ProductModelViewSet,basename='product')
router.register('api/users',UserModelViewset,basename='user')
router.register('api/carts',CartView,basename='cart')



urlpatterns = [
    path('admin/', admin.site.urls),
    path('review/<int:id>',ReviewView.as_view()),
    # path('products/',ProductView.as_view(), name='product-list'),
    # path('products/<int:id>/', ProductDetailView.as_view(), name='product-detail'),
]+router.urls
