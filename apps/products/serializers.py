from rest_framework import serializers
from .models import Brand, ProductsGroup, Feature, Product, ProductFeature, ProductGallery


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ['id', 'brand_name', 'image', 'slug']


class ProductsGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductsGroup
        fields = ['id', 'group_title', 'image', 'description', 'is_active', 'group_parent', 'register_date', 'published_date', 'update_date', 'slug']


class FeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feature
        fields = ['id', 'feature_name', 'products_group']  


class ProductFeatureSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = ProductFeature
        fields = ['id', 'product', 'feature', 'feature_id', 'value']


class ProductGallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductGallery
        fields = ['id', 'product', 'image']


class ProductSerializer(serializers.ModelSerializer):
    productsgroups = ProductsGroupSerializer(many=True, read_only=True)
    brand = BrandSerializer(read_only=True)
    features = ProductFeatureSerializer(source='product_features', many=True, read_only=True)
    gallery_images = ProductGallerySerializer(many=True, read_only=True)

 
    
    class Meta:
        model = Product
        fields = ['id', 'product_name', 'description', 'image', 'productsgroups', 'price', 'brand', 'is_active',
                  'register_date', 'published_date', 'update_date', 'features', 'gallery_images', 'slug']
