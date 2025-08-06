from django.contrib import admin
from .models import *
from django.db.models.aggregates import Count
from django.http import HttpResponse
from django.core import serializers
from django.contrib.admin.actions import delete_selected
from django.db.models import Q
from django_admin_listfilter_dropdown.filters import DropdownFilter,RelatedDropdownFilter
from django.utils.formats import number_format

#=======================================================================================================
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display =('brand_name','slug',)
    list_filter = (('brand_name',DropdownFilter),)
    search_fields = ('brand_name',)
    ordering = ('brand_name',)
   
    
#=======================================================================================================

class ProductsGroupInstanceInlineAdmin(admin.TabularInline):
    model = ProductsGroup


def deactivate_product_group(modeladmin,request,queryset):
        res=queryset.update(is_active = False)
        message = f'تعداد {res} گروه کالا غیرفعال شد'
        modeladmin.message_user(request, message)
        
            
def activate_product_group(modeladmin,request,queryset):
        res=queryset.update(is_active = True)
        message = f'تعداد {res} گروه کالا فعال شد'
        modeladmin.message_user(request, message)

def export_json(modeladmin,request,queryset):
    response=HttpResponse(content_type='application/json')
    serializers.serialize('json',queryset,stream=response)
    return response
    
    


@admin.register(ProductsGroup)
class ProductsGroupAdmin(admin.ModelAdmin):
    list_display = ('group_title','is_active','group_parent','slug','register_date','update_date','count_sub_group','count_products')
    list_filter = (('group_title',DropdownFilter),('group_parent',RelatedDropdownFilter))
    search_fields = ('group_parent',)
    ordering = ('group_parent','group_title',)
    inlines = [ProductsGroupInstanceInlineAdmin]
    actions = [deactivate_product_group,activate_product_group,export_json,delete_selected]
    list_editable = ['is_active']
     
    def get_queryset(self,request): 
        qs = super( ProductsGroupAdmin,self).get_queryset(request) 
        qs = qs.annotate(sub_group=Count('groups'), products_count=Count('products_of_groups'))
        return qs
    
    
    def count_sub_group(self,obj):
        return obj.sub_group
    
    def count_products(self, obj):
        return obj.products_count
    
    count_sub_group.short_description = 'تعداد زیر گروه ها'
    count_products.short_description = 'تعداد کالاها'
    
deactivate_product_group.short_description = 'غیرفعال کردن گروه‌های انتخاب‌شده'
activate_product_group.short_description = 'فعال کردن گروه‌های انتخاب‌شده'
delete_selected.short_description = 'حذف گروه‌های انتخاب‌شده'
export_json.short_description = 'دریافت خروجی JSON از گروه‌های انتخاب‌شده'

    
#=======================================================================================================

class ProductGalleryInstanceInlineAdmin(admin.TabularInline):
    model= ProductGallery

class ProductFeatureInstanceInlineAdmin(admin.TabularInline):
    model = ProductFeature


def deactivate_product(modeladmin,request,queryset):
        res=queryset.update(is_active = False)
        message = f'تعداد {res} کالا غیرفعال شد'
        modeladmin.message_user(request, message)
        
            
def activate_product(modeladmin,request,queryset):
        res=queryset.update(is_active = True)
        message = f'تعداد {res} کالا فعال شد'
        modeladmin.message_user(request, message)



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name','is_active','display_product_groups','brand','update_date','slug','clean_price')
    list_filter = (('brand',RelatedDropdownFilter),('productsgroups',RelatedDropdownFilter))
    search_fields = ('product_name',)
    ordering = ('update_date','product_name','price')
    actions =[deactivate_product,activate_product]
    inlines =[ProductFeatureInstanceInlineAdmin,ProductGalleryInstanceInlineAdmin]
    list_editable = ['is_active']
  
  
    deactivate_product.short_description = 'غیرفعال کردن کالای انتخاب‌شده'
    activate_product.short_description = 'فعال کردن کالای انتخاب‌شده'

    def display_product_groups(self,obj):
            return ','.join([group.group_title for group in obj.productsgroups.all()])
    
    display_product_groups.short_description = 'گروه های کالا'

    def formfield_for_manytomany(self, db_field, request, **kwargs):
       if db_field.name == 'productsgroups':
           kwargs['queryset']=ProductsGroup.objects.filter(~Q(group_parent=None))
           return super().formfield_for_manytomany(db_field, request, **kwargs)



    @admin.display(description='قیمت', ordering='price')
    def clean_price(self, obj):
        if obj.price == int(obj.price):
            return number_format(obj.price, decimal_pos=0, use_l10n=True)
        else:
            return number_format(obj.price, decimal_pos=2, use_l10n=True)
    
#=======================================================================================================
@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('feature_name',)
    list_filter = ('feature_name',)
    search_fields = ('feature_name',)
    ordering = ('feature_name',)
#=======================================================================================================

