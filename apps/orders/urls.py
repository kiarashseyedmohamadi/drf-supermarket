from django.urls import path
from .views import CartAddItemAPIView,ChangeCartItemAPIView, CleanOldCartsAPIView, OrderAPIView, MergeCartAPIView

app_name = 'orders' 

urlpatterns = [
    path('cart-add-item/', CartAddItemAPIView.as_view(), name='cart-add-item'),
    path('cart-change-item/', ChangeCartItemAPIView.as_view(), name='cart-change-item'),
    path('clean-old-carts/', CleanOldCartsAPIView.as_view(), name='clean-old-carts'),
    path('create_order/', OrderAPIView.as_view(), name='create_order'),
    path('merge-cart/', MergeCartAPIView.as_view(), name='merge-cart'),
    
]