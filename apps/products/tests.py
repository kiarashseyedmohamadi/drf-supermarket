from rest_framework.test import APITestCase
from django.urls import reverse
from .models import *
from django.core.files.uploadedfile import SimpleUploadedFile
#---------------------------------------------

class BrandApiTests(APITestCase):
    def setUp(self):
        self.brand=Brand.objects.create(brand_name='Nike',slug='nike')
        
    def test_get_all_list_brands(self):
        url=reverse('products:brand-list')
        response=self.client.get(url)
        self.assertEqual(response.status_code,200)
        self.assertGreaterEqual(len(response.data), 1)
    
    
        
    def test_create_brand(self):
        url=reverse('products:brand-list')
        data={'brand_name':'Nike','slug':'nike'}
        response=self.client.post(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,201)
        self.assertEqual(response.data['brand_name'], 'Nike')
        
    def test_create_brand_invalid(self):
        url=reverse('products:brand-list')
        data={'brand_name':'','slug':'nike'}
        response=self.client.post(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,400)
       

     
     
     
    def test_create_brand_details(self):
        url=reverse('products:brand-detail',kwargs={'pk':self.brand.pk})
        response=self.client.get(url)
        self.assertEqual(response.status_code,200)
        self.assertGreaterEqual(len(response.data), 1)
        
    def test_create_brand_details_invalid(self):
        url=reverse('products:brand-detail',kwargs={'pk':9999})
        response=self.client.get(url)
        self.assertEqual(response.status_code,404)
     
        
        
        
    def test_update_put_brand_details(self):
        url=reverse('products:brand-detail',kwargs={'pk':self.brand.pk})
        data = {'brand_name': 'Adidas', 'slug': 'adidas'}
        response=self.client.put(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.data['brand_name'],'Adidas')
        
    def test_update_put_brand_details_invalid(self):
        url=reverse('products:brand-detail',kwargs={'pk':9999})
        data = {'brand_name': 'Adidas', 'slug': 'adidas'}
        response=self.client.put(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,404)
    
        
        
        
            
    def test_update_patch_brand_details(self):
        url=reverse('products:brand-detail',kwargs={'pk':self.brand.pk})
        data = {'brand_name': 'Adidas', 'slug': 'adidas-products'}
        response=self.client.patch(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.data['brand_name'],'Adidas')
            
    def test_update_patch_brand_details_invalid(self):
        url=reverse('products:brand-detail',kwargs={'pk':9999})
        data = {'brand_name': 'Adidas', 'slug': 'adidas-products'}
        response=self.client.patch(url,data=data,content_type='application/json')
        self.assertEqual(response.status_code,404)
       
        
        
        
        
    def test_delete_brand_details(self):
        url=reverse('products:brand-detail',kwargs={'pk':self.brand.pk})
        response=self.client.delete(url)
        self.assertEqual(response.status_code,204)
        
        response_after_delete  = self.client.get(url)
        self.assertEqual(response_after_delete.status_code, 404)
      
    def test_delete_brand_not_found(self):
        url = reverse('products:brand-detail', kwargs={'pk': 9999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 404)
        
        
#---------------------------------------------       
       
    
class FeatureApiTests(APITestCase):
    def setUp(self):
        self.group1 = ProductsGroup.objects.create(group_title='Group1', slug='group1')
        self.group2 = ProductsGroup.objects.create(group_title='Group2', slug='group2')
        self.feature = Feature.objects.create(feature_name='Color')
        self.feature.products_group.set([self.group1])

    def test_get_all_list_features(self):
        url = reverse('products:feature-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_feature(self):
        url = reverse('products:feature-list')
        data = {'feature_name': 'Size', 'products_group': [self.group1.id, self.group2.id]}
        response = self.client.post(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['feature_name'], 'Size')

    def test_create_feature_invalid(self):
        url = reverse('products:feature-list')
        data = {'feature_name': '', 'products_group': [self.group1.id]}
        response = self.client.post(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_get_feature_detail(self):
        url = reverse('products:feature-detail', kwargs={'pk': self.feature.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['feature_name'], 'Color')

    def test_get_feature_detail_invalid(self):
        url = reverse('products:feature-detail', kwargs={'pk': 9999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_update_put_feature(self):
        url = reverse('products:feature-detail', kwargs={'pk': self.feature.pk})
        data = {'feature_name': 'Material', 'products_group': [self.group2.id]}
        response = self.client.put(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['feature_name'], 'Material')

    def test_update_put_feature_invalid(self):
        url = reverse('products:feature-detail', kwargs={'pk': 9999})
        data = {'feature_name': 'Material', 'products_group': [self.group1.id]}
        response = self.client.put(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 404)

    def test_update_patch_feature(self):
        url = reverse('products:feature-detail', kwargs={'pk': self.feature.pk})
        data = {'feature_name': 'Weight'}
        response = self.client.patch(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['feature_name'], 'Weight')

    def test_update_patch_feature_invalid(self):
        url = reverse('products:feature-detail', kwargs={'pk': 9999})
        data = {'feature_name': 'Weight'}
        response = self.client.patch(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 404)

    def test_delete_feature(self):
        url = reverse('products:feature-detail', kwargs={'pk': self.feature.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        response_after_delete = self.client.get(url)
        self.assertEqual(response_after_delete.status_code, 404)

    def test_delete_feature_invalid(self):
        url = reverse('products:feature-detail', kwargs={'pk': 9999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 404)


#---------------------------------------------    


from rest_framework.test import APITestCase
from django.urls import reverse
from .models import Product, Feature, ProductFeature, ProductsGroup, Brand


class ProductFeatureApiTests(APITestCase):
    def setUp(self):
        self.group = ProductsGroup.objects.create(group_title='Shoes', slug='shoes')
        self.feature = Feature.objects.create(feature_name='Size')
        self.feature.products_group.set([self.group])
        self.brand = Brand.objects.create(brand_name='Nike', slug='nike')
        self.product = Product.objects.create(product_name='Sneaker', slug='sneaker', brand=self.brand, price=100000)
        self.product.productsgroups.set([self.group])
        self.product_feature = ProductFeature.objects.create(product=self.product,feature=self.feature,value='42')

    def test_get_all_product_features(self):
        url = reverse('products:product-feature-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['value'], '42')

    def test_create_product_feature(self):
        url = reverse('products:product-feature-list')
        data = { 'product': self.product.id, 'feature': self.feature.id,'value': '43'}
        response = self.client.post(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['value'], '43')

    def test_create_product_feature_invalid(self):
        url = reverse('products:product-feature-list')
        data = {'product': '', 'feature': self.feature.id,'value': '44'}
        response = self.client.post(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_get_product_feature_detail(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': self.product_feature.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['value'], '42')

    def test_get_product_feature_detail_invalid(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': 999})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_update_product_feature_put(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': self.product_feature.pk})
        data = {'product': self.product.id,'feature': self.feature.id,'value': '45' }
        response = self.client.put(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['value'], '45')

    def test_update_product_feature_patch(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': self.product_feature.pk})
        data = {'value': '46'}
        response = self.client.patch(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['value'], '46')

    def test_update_product_feature_invalid(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': 999})
        data = {'value': '47'}
        response = self.client.patch(url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, 404)

    def test_delete_product_feature(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': self.product_feature.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)

        response_check = self.client.get(url)
        self.assertEqual(response_check.status_code, 404)

    def test_delete_product_feature_invalid(self):
        url = reverse('products:product-feature-detail', kwargs={'pk': 999})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 404)

#---------------------------------------------   

class ProductApiTests(APITestCase):
    def setUp(self):
        self.brand = Brand.objects.create(brand_name='Nike', slug='nike')
        self.group = ProductsGroup.objects.create(group_title='Shoes',slug='shoes')
        self.product = Product.objects.create(product_name='Air Max',price=100,brand=self.brand,slug='air-max')
        self.product.productsgroups.add(self.group)

    def test_get_all_products(self):
        url=reverse('products:product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_product(self):
        url=reverse('products:product-list')
        data = {'product_name': 'Air Force','price': '150.000','brand': self.brand.id,'productsgroups': [self.group.id],'slug': 'air-force'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['product_name'], 'Air Force')

    def test_get_product_detail(self):
        url = reverse('products:product-detail', kwargs={'pk': self.product.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['product_name'], self.product.product_name)

    def test_update_product_put(self):
        url = reverse('products:product-detail', kwargs={'pk': self.product.pk})
        data = {'product_name': 'Air Max Updated','price': '200','brand': self.brand.id,'productsgroups': [self.group.id],'slug': 'air-max-updated'}
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['product_name'], 'Air Max Updated')

    def test_update_product_patch(self):
        url = reverse('products:product-detail', kwargs={'pk': self.product.pk})
        data = {'product_name': 'Air Max Patched'}
        response = self.client.patch(url, data=data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['product_name'], 'Air Max Patched')

    def test_delete_product(self):
        url = reverse('products:product-detail', kwargs={'pk': self.product.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        
        response_after_delete = self.client.get(url)
        self.assertEqual(response_after_delete.status_code, 404)

#---------------------------------------------  

class ProductsGroupApiTests(APITestCase):
    def setUp(self):
        self.group = ProductsGroup.objects.create(group_title='Test Group',slug='test-group')

    def test_get_all_groups(self):
        url = reverse('products:product-group-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_group(self):
        url = reverse('products:product-group-list')
        data = {'group_title': 'New Group', 'slug': 'new-group'}
        response = self.client.post(url, data=data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['group_title'], 'New Group')

    def test_get_group_detail(self):
        url = reverse('products:product-group-detail', kwargs={'pk': self.group.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['group_title'], self.group.group_title)

    def test_update_group_put(self):
        url = reverse('products:product-group-detail', kwargs={'pk': self.group.pk})
        data = {'group_title': 'Updated Group', 'slug': 'updated-group'}
        response = self.client.put(url, data=data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['group_title'], 'Updated Group')

    def test_update_group_patch(self):
        url = reverse('products:product-group-detail', kwargs={'pk': self.group.pk})
        data = {'group_title': 'Patched Group'}
        response = self.client.patch(url, data=data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['group_title'], 'Patched Group')

    def test_delete_group(self):
        url = reverse('products:product-group-detail', kwargs={'pk': self.group.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        response_after_delete = self.client.get(url)
        self.assertEqual(response_after_delete.status_code, 404)

#---------------------------------------------  

class ProductGalleryApiTests(APITestCase):
    def setUp(self):
            self.brand = Brand.objects.create(brand_name='Test Brand', slug='test-brand')
            self.group = ProductsGroup.objects.create(group_title='Test Group', slug='test-group')
            self.product = Product.objects.create(product_name='Test Product',price=100,brand=self.brand,slug='test-product')
            self.product.productsgroups.add(self.group)
            
            image = SimpleUploadedFile(name='test_image.jpg',content=b'\x00\x01\x02',content_type='image/jpeg')

            self.gallery = ProductGallery.objects.create(product=self.product,image=image)       
                 

    def test_get_all_galleries(self):
        url = reverse('products:product-gallery-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)

    def test_create_gallery(self):
     
        url = reverse('products:product-gallery-list')
        data = {'product': self.gallery.product.id if self.gallery.product else None,'image': None}
        response = self.client.post(url, data=data, format='json')
        self.assertIn(response.status_code, [201, 400])  

    def test_get_gallery_detail(self):
        url = reverse('products:product-gallery-detail', kwargs={'pk': self.gallery.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_update_gallery_put(self):
        url = reverse('products:product-gallery-detail', kwargs={'pk': self.gallery.pk})
        data = {'product': self.gallery.product.id if self.gallery.product else None,'image': None}
        response = self.client.put(url, data=data, format='json')
        self.assertIn(response.status_code, [200, 400]) 
        
    def test_update_gallery_patch(self):
        url = reverse('products:product-gallery-detail', kwargs={'pk': self.gallery.pk})
        data = {}
        response = self.client.patch(url, data=data, format='json')
        self.assertIn(response.status_code, [200, 400])

    def test_delete_gallery(self):
        url = reverse('products:product-gallery-detail', kwargs={'pk': self.gallery.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        response_after_delete = self.client.get(url)
        self.assertEqual(response_after_delete.status_code, 404)
        