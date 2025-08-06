from django.db import models
from django.utils import timezone
from django.urls import reverse
from django.db.models import Max,Sum,Avg
#from middlewares.middleware import thread_local


#=================================================================================================================
def Upload_brand_image(instance,filename):
    return f'images/Brand/{filename}'

class Brand(models.Model):
    brand_name=models.CharField(max_length=100,verbose_name='نام برند')
    image = models.ImageField(upload_to = Upload_brand_image,verbose_name='تصویر برند کالا', blank=True, null=True)
    slug = models.SlugField(max_length=200,null=True)

    def __str__(self):
        return self.brand_name
    
    class Meta:
        verbose_name = 'برند'
        verbose_name_plural= 'برندها'

#=================================================================================================================

def Upload_ProductsGroup_image(instance,filename):
    return f'images/productsGroup/{filename}'
    
class ProductsGroup(models.Model):
    group_title = models.CharField(max_length=100,verbose_name='عنوان گروه کالا')
    image = models.ImageField(upload_to=Upload_ProductsGroup_image,verbose_name='تصویر گروه کالا', blank=True, null=True)
    description = models.TextField(blank=True,null=True,verbose_name='توضیحات گروه کالا')
    is_active = models.BooleanField(default=True,blank=True,verbose_name='وضعیت فعال/غیرفعال')
    group_parent = models.ForeignKey('ProductsGroup',on_delete=models.CASCADE,verbose_name='والد گروه کالا',blank=True,null=True,related_name='groups')
    register_date = models.DateField(auto_now_add=True,verbose_name='تاریخ درج کالا')
    published_date = models.DateTimeField(default=timezone.now,verbose_name='تاریخ انتشار')
    update_date = models.DateTimeField(auto_now=True,verbose_name='تاریخ آخرین به روزرسانی')
    slug =models.SlugField(max_length=200,null=True) 
    
    def __str__(self):
        return self.group_title
     
    
    class Meta:
        verbose_name= 'گروه کالا'
        verbose_name_plural= 'گروه های کالا'
        
        
#=================================================================================================================

class Feature(models.Model):
    feature_name = models.CharField(max_length=100,verbose_name='نام ویژگی')
    products_group = models.ManyToManyField(ProductsGroup,verbose_name='گروه کالا',related_name = 'features_of_groups')
    
    def __str__(self):
        return self.feature_name
    
    
    class Meta:
        verbose_name= 'ویژگی'
        verbose_name_plural= 'ویژگی ها'
        
#=================================================================================================================

def Upload_Product_image(instance,filename):
    return f'images/product/{filename}'

class Product(models.Model):
    product_name = models.CharField(max_length=500,verbose_name='نام کالا')
    description	= models.TextField(blank=True,null=True,verbose_name=' توضیحات کالا')
    image = models.ImageField(upload_to = Upload_Product_image ,verbose_name='تصویر کالا', blank=True, null=True)
    productsgroups = models.ManyToManyField(ProductsGroup,verbose_name='گروه کالا',related_name='products_of_groups')
    price = models.DecimalField(max_digits=10, decimal_places=3, default=0, verbose_name='قیمت کالا')
    brand = models.ForeignKey(Brand,on_delete=models.CASCADE,null=True,verbose_name='برند',related_name='brands')   
    is_active = models.BooleanField(default=True,blank=True,verbose_name='وضعیت فعال/غیرفعال')
    register_date = models.DateField(auto_now_add=True,verbose_name='تاریخ درج کالا')
    published_date = models.DateTimeField(default=timezone.now,verbose_name='تاریخ انتشار')
    update_date = models.DateTimeField(auto_now=True,verbose_name='تاریخ آخرین به روزرسانی')
    features = models.ManyToManyField(Feature,through='ProductFeature')
    slug =models.SlugField(max_length=200,null=True) 
    
    
    def __str__(self):
        return self.product_name

    #--------------------------------------------------------------------
    
    def get_absolute_url(self):
        return reverse("products:product_Details", kwargs={'slug':self.slug})

    #--------------------------------------------------------------------

    def get_percent_by_discount(self):
        now=timezone.now()
        valid_discount=self.discount_basket_details2.filter(
            
            discount_basket__start_date__lte=now,
            discount_basket__end_date__gte=now,
            discount_basket__is_active=True
                
        )
        if valid_discount.exists():
            max_discount = valid_discount.aggregate(max_discount=Max('discount_basket__discount'))['max_discount']
            return max_discount
        return 0
    
    #---------------------------------------------------------------------
              
    def get_price_after_discount(self):
        discount_percent = self.get_percent_by_discount()
        if discount_percent:
            return self.price - (self.price * discount_percent / 100)
        return self.price
            
            
    #--------------------------------------------------------------------

    def get_number_in_werehouse(self):
        sum1=self.warehouse_products.filter(warehouse_type_id=1).aggregate(Sum('qty'))
        sum2=self.warehouse_products.filter(warehouse_type_id=2).aggregate(Sum('qty'))
        input=0
        if sum1['qty__sum']!=None:
            input=sum1['qty__sum']
        output=0
        if sum2['qty__sum']!=None:
            output=sum2['qty__sum']
        return input - output
        
      #--------------------------------------------------------------------
        
    def get_user_score(self, request):
        score = 0
        user_score = self.scoring_product.filter(scoring_user=request.user)
        if user_score.exists():
            score = user_score.first().score
        return score
    
    #--------------------------------------------------------------------      
        
    def get_average_score(self):
        avgScore=self.scoring_product.all().aggregate(Avg('score'))['score__avg']
        if avgScore==None:
            avgScore=0
        return int(avgScore)
        
    #--------------------------------------------------------------------  


    class Meta:
        verbose_name= 'کالا'
        verbose_name_plural= 'کالاها'


#=================================================================================================================

class ProductFeature(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='کالا',related_name='product_features')
    feature = models.ForeignKey(Feature,on_delete=models.CASCADE,verbose_name='ویژگی')
    value = models.CharField(max_length=100, verbose_name='مقدار ویژگی کالا')
    
    
    
    def __str__(self):
        return f'{self.product} - {self.feature} : {self.value}'
    
    class Meta: 
        verbose_name= 'ویژگی محصول'
        verbose_name_plural= 'ویژگی محصولات'
        
        
#=================================================================================================================

def Upload_product_gallery(instance,filename):
    return f'images/product_gallery/{filename}'

class ProductGallery(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,verbose_name='کالا',related_name='gallery_images')
    image = models.ImageField(upload_to = Upload_product_gallery,verbose_name='تصویر کالا', blank=True, null=True)
    
    class Meta: 
        verbose_name= 'تصویر'
        verbose_name_plural= 'تصاویر'
    
#=================================================================================================================    

