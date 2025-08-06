from rest_framework.test import APITestCase
from django.urls import reverse
from apps.products.models import *
from .models import *
from django.utils import timezone
from datetime import timedelta
from apps.accounts.models import CustomUser


#-----------------------------

class CartAddItemTest(APITestCase):
    def setUp(self):
        brand = Brand.objects.create(brand_name="روزانه")
        productsGroup = ProductsGroup.objects.create(group_title="لبنیات")
        feature = Feature.objects.create(feature_name="وزن")
        feature.products_group.add(productsGroup)
        self.product = Product.objects.create(product_name='پنیر روزانه', price=120000, brand=brand, slug='panir-roozane')
        self.product.productsgroups.add(productsGroup)
        ProductFeature.objects.create(product=self.product, feature=feature, value='500 گرم')

    def test_add_item_to_cart(self):
        url = reverse('orders:cart-add-item')
        data = {'product_id': self.product.id, 'qty': 2}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertIn('cart_uuid', response.data)
        self.assertEqual(response.data['message'], "محصول با موفقیت به سبد خرید اضافه شد.")

#-----------------------------

class ShowCartTest(APITestCase):
    def setUp(self):
        self.cart=Cart.objects.create( cart_uuid= "123e4567-e89b-12d3-a456-426614174000")
        
        brand = Brand.objects.create(brand_name="روزانه")
        productsGroup = ProductsGroup.objects.create(group_title="لبنیات")
        feature = Feature.objects.create(feature_name="وزن")
        feature.products_group.add(productsGroup)
        self.product = Product.objects.create(product_name='پنیر روزانه', price=120000, brand=brand, slug='panir-roozane')
        self.product.productsgroups.add(productsGroup)
        ProductFeature.objects.create(product=self.product, feature=feature, value='500 گرم')
        
        self.cartitem=CartItem.objects.create( cart= self.cart,product= self.product)
        
#-----------------------------

class ChangeCartItemTest(APITestCase):
      def setUp(self):
        self.cart=Cart.objects.create( cart_uuid= "123e4567-e89b-12d3-a456-426614174000")
        
        brand = Brand.objects.create(brand_name="روزانه")
        productsGroup = ProductsGroup.objects.create(group_title="لبنیات")
        feature = Feature.objects.create(feature_name="وزن")
        feature.products_group.add(productsGroup)
        self.product = Product.objects.create(product_name='پنیر روزانه', price=120000, brand=brand, slug='panir-roozane')
        self.product.productsgroups.add(productsGroup)
        ProductFeature.objects.create(product=self.product, feature=feature, value='500 گرم')
        
        self.cartitem=CartItem.objects.create( cart= self.cart,product= self.product)
        
        self.url = reverse('orders:cart-change-item')
        
        
        
      def test_change_qty(self):
            data = {'cart_uuid': self.cart.cart_uuid,'product_id': self.product.id,'qty': 5 }
            response = self.client.post(self.url, data, format='json')
            self.assertEqual(response.status_code, 200)
            self.cartitem.refresh_from_db()
            self.assertEqual(self.cartitem.qty, 5)
            
            
            
      def test_delete_item_when_qty_zero(self):
        data = {'cart_uuid': self.cart.cart_uuid,'product_id': self.product.id,'qty': 0}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 200)
        exists = CartItem.objects.filter(id=self.cartitem.id).exists()
        self.assertFalse(exists)
        
#-----------------------------

class CleanOldCartsTest(APITestCase):
  def setUp(self):
    self.cart=Cart.objects.create( cart_uuid= "123e4567-e89b-12d3-a456-426614174000",is_ordered=False)
    Cart.objects.filter(id=self.cart.id).update(created_at=timezone.now() - timedelta(days=7))
 
  def test_clean_old_carts(self):
    response = self.client.delete('/orders/clean-old-carts/')
    self.assertEqual(response.status_code, 200)
    self.assertEqual(response.data['deleted_carts_count'], 1)
    self.assertFalse(Cart.objects.filter(id=self.cart.id).exists())

#-----------------------------

class MergeCartTest(APITestCase):
  def setUp(self):
    self.user=CustomUser.objects.create(mobile_number='09122003030', email ='ewhbdj@gmail.com', name ='alireza',family='rad',is_active=True,active_code=26589)
    self.user.set_password('testpass123')
    self.user.save()
    self.customer=Customer.objects.create(user=self.user,phone_number='09122003030',address='tehran,vanak,khiyaban khodami, pelak 13')
    self.cart=Cart.objects.create( cart_uuid= "123e4567-e89b-12d3-a456-426614174000",is_ordered=False)
    self.cart_stable=Cart.objects.create( cart_uuid= "655e2353-e22b-98d7-a524-826614174111", customer=self.customer,is_ordered=False)
    
    brand = Brand.objects.create(brand_name="روزانه")
    productsGroup = ProductsGroup.objects.create(group_title="لبنیات")
    feature = Feature.objects.create(feature_name="وزن")
    feature.products_group.add(productsGroup)
    self.product = Product.objects.create(product_name='پنیر روزانه', price=120000, brand=brand, slug='panir-roozane')
    self.product.productsgroups.add(productsGroup)
    ProductFeature.objects.create(product=self.product, feature=feature, value='500 گرم')
    
    CartItem.objects.create(cart=self.cart, product=self.product, qty=2)
    CartItem.objects.create(cart=self.cart_stable, product=self.product, qty=1)
    
    
    
  def test_merge_cart(self):
      login_successful = self.client.login(mobile_number='09122003030', password='testpass123')
      url = reverse('orders:merge-cart')
      response = self.client.post(url, {'cart_uuid': self.cart.cart_uuid}, format='json')

      self.assertEqual(response.status_code, 200)
      self.assertEqual(response.data['detail'], 'Cart merged successfully.')


      guest_items = CartItem.objects.filter(cart=self.cart)
      self.assertEqual(guest_items.count(), 0)

     
      stable_items = CartItem.objects.filter(cart=self.cart_stable)
      self.assertEqual(stable_items.count(), 1)
      self.assertEqual(stable_items.first().qty, 3)
    

#-----------------------------

class OrderTest(APITestCase):
  def setUp(self):
    self.user=CustomUser.objects.create(mobile_number='09122003030', email ='ewhbdj@gmail.com', name ='alireza',family='rad',is_active=True,active_code=26589)
    self.user.set_password('testpass123')
    self.user.save()
    self.customer=Customer.objects.create(user=self.user,phone_number='09122003030',address='tehran,vanak,khiyaban khodami, pelak 13')
    self.payment_type= PaymentType.objects.create( payment_title='پرداخت درب محل')
    
    
  def test_create_order(self):
    login_successful = self.client.login(mobile_number='09122003030', password='testpass123')
    self.assertTrue(login_successful, "Login failed! Check credentials in test.")
    data = {"payment_type": self.payment_type.id}
    response = self.client.post('/orders/create_order/', data, format='json')
    self.assertEqual(response.status_code, 201)
  

  
  
      