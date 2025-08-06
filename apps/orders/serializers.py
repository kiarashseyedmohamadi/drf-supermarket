from rest_framework import serializers
from .models import *
from apps.accounts.serializers import CustomerSerializer
from apps.products.serializers import ProductSerializer

#----------------------------

class OrderStateSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = OrderState
        fields = ['id','order_state_title']
        read_only_fields = ['id', 'order_state_title']
        
#----------------------------        

class PaymentTypeSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = PaymentType
        fields = ['id','payment_title']

#---------------------------- 

class OrderDetailsSerializer(serializers.ModelSerializer):
    product = ProductSerializer()
    
    class Meta :
        model = OrderDetails
        fields = ['qty','price','product']
        
#----------------------------
              
class OrderSerializer(serializers.ModelSerializer):
    
    customer = CustomerSerializer(read_only=True)
    payment_type = serializers.PrimaryKeyRelatedField(queryset=PaymentType.objects.all())
    order_state = OrderStateSerializer(read_only=True)
    orders_details1 = OrderDetailsSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    
    
    def get_total_price(self, obj):
        return obj.get_order_total_price()

    
    class Meta:
        model = Order
        fields = ['id','description','discount','customer','payment_type','order_state','orders_details1','total_price']
        read_only_fields = ['register_date','update_date','is_finaly','total_price']
        
#----------------------------

class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer()

    class Meta:
        model = CartItem
        fields = ['product', 'qty']

#----------------------------
