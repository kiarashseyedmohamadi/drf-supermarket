from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import uuid 
from.models import Cart,CartItem
from django.shortcuts import get_object_or_404
from apps.products.models import Product
from .serializers import CartItemSerializer,OrderSerializer
from django.utils import timezone
from datetime import timedelta
from rest_framework.permissions import IsAuthenticated
#-----------------------------------------------------

class CartAddItemAPIView(APIView):
    def post(self, request):
        cart_uuid = request.data.get('cart_uuid') 
        if not cart_uuid:
            cart_uuid = str(uuid.uuid4())
            cart = Cart.objects.create(cart_uuid=cart_uuid)
        else:
            cart = Cart.objects.get(cart_uuid=cart_uuid)

        product_id = request.data.get('product_id')
        qty = int(request.data.get('qty', 1))

        product = get_object_or_404(Product, id=product_id)

        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            cart_item.qty += qty
        else:
            cart_item.qty = qty
        cart_item.save()

        response=Response({"cart_uuid": cart_uuid, "message": "محصول با موفقیت به سبد خرید اضافه شد."}, status=status.HTTP_201_CREATED) 
        response.set_cookie(key='cart_uuid',value=cart_uuid,max_age=60*60*24*7,httponly=True,samesite='Lax' )
        return response
                       
#-----------------------------------------------------
 
class ShowCartAPIView(APIView):
    def get(self, request):
        cart_uuid = request.COOKIES.get('cart_uuid')
        if not cart_uuid:
            return Response({"error": "cart_uuid الزامی است."}, status=status.HTTP_400_BAD_REQUEST)
        
        cart = get_object_or_404(Cart, cart_uuid=cart_uuid)
        cart_items = CartItem.objects.filter(cart=cart)
        
        serializer = CartItemSerializer(cart_items, many=True)
            
        return Response({"items": serializer.data})
    
#-----------------------------------------------------

class ChangeCartItemAPIView(APIView):
    def post(self, request):
        product_id=request.data.get('product_id')
        qty=request.data.get('qty')
        cart_uuid=request.data.get('cart_uuid')
        
        if product_id is not None and qty is not None and cart_uuid:
            product=get_object_or_404(Product,id=product_id)
            cart = get_object_or_404(Cart, cart_uuid=cart_uuid)
            cartItem=get_object_or_404(CartItem,cart=cart,product=product)
            
            if int(qty) == 0:
                cartItem.delete()
                return Response({"message": "آیتم حذف شد."}, status=status.HTTP_200_OK)
            else:
                cartItem.qty=int(qty)
                cartItem.save()
                return Response({"message": "تعداد آیتم به‌روزرسانی شد."}, status=status.HTTP_200_OK)
        
        return Response({"error": "فیلدهای مورد نیاز ارسال نشده‌اند."}, status=status.HTTP_400_BAD_REQUEST)
#-----------------------------------------------------               

class CleanOldCartsAPIView(APIView):
     def delete(self, request):
       cutoff_date = timezone.now()-timedelta(days=3)
       deleted=Cart.objects.filter(is_ordered=False,created_at__lt=cutoff_date).delete()[0]
       return Response({"deleted_carts_count": deleted}, status=status.HTTP_200_OK)

#-----------------------------------------------------     
            
class MergeCartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        cart_uuid = request.data.get('cart_uuid')
        temp_cart = get_object_or_404(Cart, cart_uuid=cart_uuid)

        stable_cart = Cart.objects.filter(customer=request.user.customer, is_ordered=False).first()

        if stable_cart:
            for item in temp_cart.items.all():
                stable_item = stable_cart.items.filter(product=item.product).first()
                if stable_item:
                    stable_item.qty += item.qty
                    stable_item.save()
                else:
                    item.cart = stable_cart
                    item.save()
            temp_cart.delete()  
        else:
            temp_cart.customer = request.user.customer
            temp_cart.is_ordered = False
            temp_cart.save()

        return Response({"detail": "Cart merged successfully."})

#-----------------------------------------------------    

class OrderAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
       serializer=OrderSerializer(data=request.data)
       
       if serializer.is_valid():
           serializer.save(customer=request.user.customer)
           
           return Response(serializer.data,status=201)
       return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
       
#-----------------------------------------------------       
                   
    
       
    
                
            

               
            
    