from django.shortcuts import render, redirect
from .models import *
import datetime

def item(request):
    items = Item.objects.all()
    return render(request, 'item.html', {'items': items})

def order(request):
    orders = Order.objects.all()
    return render(request, 'order.html', {'orders': orders})

def purchase(request):
    purchase = Purchase.objects.all()
    return render(request, 'purchase.html', {'purchase': purchase})

def buy_item(request, item_id):
    item = Item.objects.get(item_id=item_id)
    user = User.objects.first()

    order = Order(
        order_id=Order.objects.count() + 1,
        user_id=user,
        date=datetime.date.today()
    )
    order.save()

    Purchase.objects.create(
        order_id=order,
        item_id=item,
        quantity=1
    )

    return redirect('/orders/')