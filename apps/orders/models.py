from django.db import models
from apps.accounts.models import Customer
from django.utils import timezone
from apps.products.models import Product
import uuid
#==============================================================================================================

class OrderState(models.Model):
    order_state_title = models.CharField(max_length=50,verbose_name='عنوان وضعیت سفارش')
    
    def __str__(self):
         return self.order_state_title
     
    class Meta:
        verbose_name = 'وضعیت سفارش'
        verbose_name_plural = 'انواع وضعیت های سفارش'
#==============================================================================================================

class PaymentType(models.Model):
    payment_title=models.CharField(max_length=50,verbose_name='نوع پرداخت')
    
    def __str__(self):
        return self.payment_title
    
    class Meta:
        verbose_name = 'نوع پرداخت'
        verbose_name_plural = 'انواع روش های پرداخت'
        
#==============================================================================================================

class Order(models.Model):
    customer = models.ForeignKey(Customer,on_delete=models.CASCADE,related_name='orders',verbose_name='مشتری')
    register_date = models.DateField(default=timezone.now,verbose_name='تاریخ درج سفارش')
    update_date = models.DateField(auto_now=True,verbose_name='تاریخ ویرایش سفارش')
    is_finaly = models.BooleanField(default=False,verbose_name='نهایی شده')
    discount = models.IntegerField(default=0,null=True,blank=True,verbose_name='تخفیف روی فاکتور')
    description = models.TextField(null=True,blank=True,verbose_name='توضیحات')
    payment_type = models.ForeignKey(PaymentType,default=None,verbose_name='نوع پرداخت',on_delete=models.CASCADE,null=True,blank=True,related_name='payment_types')
    order_state = models.ForeignKey(OrderState,on_delete=models.CASCADE,verbose_name='وضعیت سفارش',related_name = 'orders_states',null=True,blank=True)
    
    
    def get_order_total_price(self):
        sum = 0
        for item in self.orders_details1.all():
            sum += item.price * item.qty

        if sum > 500000:
            shipping_cost = 0
        else:
            shipping_cost = 25000

        tax = sum * 0.09

        total = sum + shipping_cost + tax - self.discount

        return total

        
    def __str__(self):
            return f'{self.customer}\t{self.id}\t{self.is_finaly}'

    class Meta:
            verbose_name = 'سفارش'
            verbose_name_plural = 'سفارشات'
        
#==============================================================================================================

class OrderDetails(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name='orders_details1',verbose_name='سفارش')
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='orders_details2',verbose_name='کالا')
    qty = models.PositiveIntegerField(default=1,verbose_name='تعداد')
    price = models.IntegerField(verbose_name='قیمت کالا در فاکتور')
    
    def __str__(self):
        return f'{self.order}\t{self.product}\t{self.qty}\t{self.price}'
    
#==============================================================================================================

class Cart(models.Model):
    cart_uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_ordered = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Cart {self.cart_uuid} - Customer: {self.customer}"

#------------------------

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"{self.product} x {self.qty}"

#==============================================================================================================
