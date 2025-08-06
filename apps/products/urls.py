from django.urls import path
from .views import *





app_name='products'
urlpatterns = [
    # Brand
    path('brands/', BrandApiView.as_view(), name='brand-list'),
    path('brands/<int:pk>/', BrandDetailApiView.as_view(), name='brand-detail'),


    # Feature
    path('features/', FeatureApiView.as_view(), name='feature-list'),
    path('features/<int:pk>/', FeatureDetailApiView.as_view(), name='feature-detail'),

    # ProductFeature
    path('product-features/', ProductFeatureApiView.as_view(), name='product-feature-list'),
    path('product-features/<int:pk>/', ProductFeatureDetailApiView.as_view(), name='product-feature-detail'),

    # Product
    path('products/', ProductApiView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailApiView.as_view(), name='product-detail'),

    # ProductsGroup
    path('product-groups/', ProductsGroupApiView.as_view(), name='product-group-list'),
    path('product-groups/<int:pk>/', ProductsGroupDetailApiView.as_view(), name='product-group-detail'),

    # ProductGallery
    path('product-galleries/', ProductGalleryApiView.as_view(), name='product-gallery-list'),
    path('product-galleries/<int:pk>/', ProductGalleryDetailApiView.as_view(), name='product-gallery-detail'),


    
]
