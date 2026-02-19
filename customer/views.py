import json
from django.shortcuts import render, redirect
from django.views import View
from django.db.models import Q
from django.core.mail import send_mail
from .models import MenuItem, OrderModel, Category
# Create your views here.

class base(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'customer/base.html')
    
class About(View):
    def get(self, request, *args, **kwargs):
        return render(request, 'customer/about.html')
    
class Order(View):
    def get(self, request, *args, **kwargs):


        #get item from each category
        appetizers = MenuItem.objects.filter(category__name__contains='Appetizer')
        drinks = MenuItem.objects.filter(category__name__contains='Drink')
        entres = MenuItem.objects.filter(category__name__contains='Entre')
        refresh = MenuItem.objects.filter(category__name__contains='Refresh')



        #pass into context
        context = {
            'appetizers':appetizers,
            'drinks':drinks,
            'entres':entres,
            'refresh':refresh,
        }

        return render(request, 'customer/order.html', context)
    
    def post (self, request, *args, **kwargs):
        name= request.POST.get('name')
        email= request.POST.get('email')
        city= request.POST.get('city')
        state= request.POST.get('state')
        street = request.POST.get('street')
        zip_code= request.POST.get('zip')

        
        order_items = {
            'items':[]
        }

        items =request.POST.getlist('items[]')

        for item in items:
            menu_item = MenuItem.objects.get(pk__contains=int(item))
            item_data ={
                'id':menu_item.pk,
                'name':menu_item.Name,
                'price':menu_item.price,
            }

            order_items['items'].append(item_data)

            price = 0
            item_ids =[]

            for item in order_items['items']:
                price += item['price']
                item_ids.append(item['id'])

            order = OrderModel.objects.create(
                price = price,
                name = name,
                email= email,
                city = city,
                state = state,
                street = street,
                zip_code = zip_code
                )
            order.items.add(*item_ids)


            # after everything we need to send the confirmation to the user
            
            body =('Thank you for your order! Your food is being made and will be deliverd soon\n'
                   f'Your total: {price}\n'
                   'Thank you again for ordering with us')
            
            send_mail(
                'Thank you for your order!',
                body,
                'test123@gmail.com',
                [email],
                fail_silently=False
            )

        context = {
        'items': order_items['items'],
        'price': price
        }

        return redirect('order-confirmation',pk=order.pk)

class OrderConfirmation(View):
    def get (self, request, pk, *args, **kwargs):
        order = OrderModel.objects.get(pk=pk)

        context = {
            'pk':order.pk,
            'item' :order.items,
            'price' :order.price,
        }

        return render(request,'customer/order_confirmation.html', context) 
    
    def post(self, request, pk,*args, **kwargs): 
        data = json.loads(request.body)

        if data['isPaid']:
            order = OrderModel.objects.get(pk=pk)
            order.is_paid = True
            order.save()
            
        return redirect('payment-confirmation')

class OrderPayConfirmation(View):
    def get(self, request, *args,**kwargs):
        return render(request, 'customer/order_pay_confirmation.html')
    
class Menu(View):
    def get(self, request, *args,**kwargs):
        menu_items = MenuItem.objects.all()

        context ={
            'menu_items' : menu_items
        }

        return render(request, 'customer/menu.html',context)
    
class MenuSearch(View):
    def get(self, request, *args, **kwargs):
        query = self.request.GET.get("q")

        menu_items = MenuItem.objects.filter(
            Q(Name__icontains=query),
            Q(price__icontains=query),
            Q(description__icontains=query),
        )

        context = {
            'menu_items': menu_items
        }

        return render(request, 'customer/menu.html', context)