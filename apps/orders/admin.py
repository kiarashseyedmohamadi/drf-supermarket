from django.contrib import admin
from .models import Order,OrderDetails,OrderState


class OrderDetailsInline(admin.TabularInline):
    model=OrderDetails
    extra = 3


@admin.register(Order)
class Orderadmin(admin.ModelAdmin):
    list_display=['customer','order_state','register_date','is_finaly','discount']
    list_filter = ['customer','register_date','is_finaly','discount']
    search_fields =['customer__user__username']
    ordering =['register_date','discount']
    inlines = [OrderDetailsInline]

 


@admin.register(OrderState)
class OrderStateAdmin(admin.ModelAdmin):
    list_display=['id','order_state_title']
   