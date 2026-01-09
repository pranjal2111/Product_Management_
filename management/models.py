from django.db import models
from django.utils.safestring import mark_safe


# Create your models here.

STATUS_CHOICES = [('Available', 'Available'),('Unavailable', 'Unavailable')]

class registermodel(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    phone=models.CharField(max_length=15, unique=True)
    password=models.CharField(max_length=100)
    address=models.TextField()
    gender=models.CharField(max_length=20)
    role=models.CharField(max_length=20)
    profilepicture=models.ImageField(upload_to='photos')

    def profile_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.profilepicture.url))

    profile_photo.allow_tags = True

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):

    name = models.CharField(max_length=20)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='product_images',blank=True,null=True)
    def image_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.image.url))

    image_photo.allow_tags = True

    price = models.FloatField()
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    admin=models.ForeignKey(registermodel,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class productimage(models.Model):
    productid=models.ForeignKey(Product,on_delete=models.CASCADE)
    pimage=models.ImageField(upload_to='product_images')
    def p_photo(self):
        return mark_safe('<img src="{}" width="100"/>'.format(self.pimage.url))

    p_photo.allow_tags = True

