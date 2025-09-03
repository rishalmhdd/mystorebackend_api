from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator,MinValueValidator



# Create your models here.

class Product(models.Model):
    name=models.CharField(unique=True,max_length=200)
    price=models.PositiveIntegerField()
    description=models.CharField(max_length=500)
    category=models.CharField(max_length=150)
    image=models.ImageField(upload_to='image',null=True)

    def __str__(self):
        return self.name
    
    @property
    def avg_raiting(self):
        rate=self.reviews_set.all().values_list('raiting',flat=True)
        if rate:
            return sum(rate)/len(rate)
        else:
            return 0    
    @property
    def review_count(self):
        rate=self.reviews_set.all()
        if rate:
            return rate.count()
        else:
            return 0   


class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    date=models.DateTimeField(auto_now_add=True)


class Reviews(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    raiting=models.PositiveIntegerField(validators=[MinValueValidator(1),MaxValueValidator(5)])
    comment=models.CharField(max_length=200)

    def __str__(self):
        return self.comment

