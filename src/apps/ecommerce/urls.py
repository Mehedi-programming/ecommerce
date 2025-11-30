from django.urls import path
from .views import *

urlpatterns = [
    path('category-create/', category_create, name='category_create'),
    path('category-list/', category_list, name='category_list'),
    path('sub_category_created/<int:cat_id>/', sub_category_created, name='sub_category_created'),
    path('product_create/<int:sub_cat_id>/', product_create, name='product_create'),
    # path('category-create/', category_create, name='category_create'),
    # path('category-create/', category_create, name='category_create'),
]
