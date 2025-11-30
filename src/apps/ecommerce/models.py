from django.db import models
from apps.accounts.models import User
from django.utils.text import slugify


# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=250)
    created_at = models.DateTimeField(auto_now_add=True)
    deleted_at = models.DateTimeField(auto_now=True)


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategory')
    subcategory_name = models.CharField(max_length=155)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Product(models.Model):
    status = (
        ('IN_STOCK', 'In_stock'),
        ('OUT_OF_STOCK', 'Out_of_stock')
    )
    # category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='product')
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE, related_name='Product')
    name = models.CharField(max_length=250)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    description = models.TextField()
    status = models.CharField(max_length=15, choices=status, default="In_stock")
    images = models.ImageField(upload_to=None, height_field=None, width_field=None, max_length=100)
    slug = models.SlugField(max_length=300, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if self.name and not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1

            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter +=1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    

class Product_review(models.Model):
    prduct = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_review')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='product_review')
    rating = models.PositiveIntegerField(choices=((1, '1 stars'), (2, '2 stars'), (3, '3 stars'), (4, '4 stars'), (5, '5 stars')))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('reviewer', 'prduct') 
    

class Product_variant(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_variant')
    color = models.CharField(max_length=20)
    size = models.IntegerField()
    price = models.DecimalField(max_digits=7, decimal_places=2)


class Inventory(models.Model):
    product_variant = models.ForeignKey(Product_variant, on_delete=models.CASCADE, related_name='inventory')
    quantity = models.IntegerField(default=1)
    sku = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.sku


class Order(models.Model):
    current_status=(
            ("PENDING", "Pending"),
            ("CONFIRMED", "Confirmed"),
            ("SHIPPING", "Shipping"),
            ("DELIVERED", "Delivered"),
            ("CANCELLED", "Cancelled"),
    )
    payment_status_choices=(
            ("PAID", "Paid"),
            ("UNPAID", "Unpaid"),
            ("FAILED", "Failed"),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE,related_name='orders')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    discount_amount = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    gross_amount = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=current_status, default="Pending")
    payment_status = models.CharField(max_length=20,choices=payment_status_choices, default="Unpaid")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Order {self.id} - {self.user}"
    

class Cart(models.Model):
    ordered = models.BooleanField(default=False)
    total_price = models.DecimalField(max_digits=8, decimal_places=2, default=0)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='cartitem')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cartitem')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='cartitem')
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)



class Order_item(models.Model):
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_item')
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='order_item')
    product_variant_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE, related_name='order_item')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    quantity = models.IntegerField()


class Shipping_addresses(models.Model):
    country = (
        ('BANGLADESH', 'Bangladesh'),
        ('PAKISTAN', 'Pakishtan'),
        ('MALAYSIA', 'Malaysia'),
        ('INDIA', 'India')
    )
    order_id = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='shipping_addresses')
    user_id  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='shipping_addresses')
    country = models.CharField(max_length=20, choices=country, default='Bangladesh')
    district = models.CharField(max_length=250)
    city = models.CharField(max_length=100)
    phone = models.IntegerField()


class Wishlist(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE, related_name='wishlist')
    product_id  = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='wishlist')
    product_variant_id = models.ForeignKey(Product_variant, on_delete=models.CASCADE, related_name='wishlist')


class Offers(models.Model):
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='offers')
    coupon_code = models.CharField(max_length=100, unique=True, null=True, blank=True)
    discount_value = models.DecimalField(max_digits=7, decimal_places=2, default=0)
    start_date = models.DateTimeField(auto_now_add=True)
    ending_data = models.DateTimeField(auto_now=True)
    description = models.TextField() 

