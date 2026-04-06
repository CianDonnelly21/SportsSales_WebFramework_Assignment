from django.db import models
from django.contrib.auth.models import User

class Order(models.Model):
    order_id = models.IntegerField(primary_key = True)
    date = models.DateField()
    user = models.ForeignKey(User, on_delete = models.CASCADE)

    def __str__(self):
        return f'Order No.{self.order_id}'

class Item(models.Model):
    item_id = models.IntegerField(primary_key = True)
    name = models.CharField(max_length = 20)
    price = models.FloatField()
    description = models.CharField(max_length = 30)

    def __str__(self):
        return self.name

class OrderItem(models.Model):
    orderItem_id = models.IntegerField(primary_key = True)
    order_id = models.ForeignKey(Order, on_delete = models.CASCADE)
    item_id = models.ForeignKey(Item, on_delete = models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return f'{self.item_id} - (x{self.quantity})'

class Role(models.Model):
    role_id = models.IntegerField(primary_key = True)
    name = models.CharField(max_length = 20)

    def __str__(self):
        return f'Role No.{self.role_id} - Role {self.name} '

class Payment(models.Model):
    payment_id = models.IntegerField(primary_key = True)
    order_id = models.ForeignKey(Order, on_delete = models.CASCADE)
    method = models.CharField(max_length = 30)
    status = models.CharField(max_length = 20)

    def __str__(self):
        return f'Payment No.{self.payment_id} - Method {self.method} - Status {self.status}'