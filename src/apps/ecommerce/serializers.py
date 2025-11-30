from rest_framework import serializers
from .models import *


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']

    def create(self, validated_data):
        category_name = validated_data.get('category_name')
        category = Category.objects.filter(category_name=category_name)
        if category:
            raise serializers.ValidationError("This category already exist.")
        category_obj = Category.objects.create(**validated_data)
        return category_obj


class SubCategorySerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)

    class Meta:
        model = SubCategory
        fields = ['id', 'category', 'subcategory_name']

    # def create(self, validated_data):
    #     # category = validated_data.pop('category')
    #     # print ('======', validated_data)
    #     subcategory_name = validated_data.get('subcategory_name')
    #     subcategory = SubCategory.objects.filter(subcategory_name=subcategory_name)
    #     if subcategory:
    #         raise serializers.ValidationError("Sorry, this subcategory you already exist.")
    #     subcategory = SubCategory.objects.create(**validated_data)

    #     return subcategory

        # if category:
        #     category_obj, _ = Category.objects.get_or_create(name=category.stripe().lower())
        #     subcategory.category = category_obj
        #     subcategory.save()


class ProductSerializer(serializers.ModelSerializer):
    subcategory = SubCategorySerializer(read_only=True)

    class Meta: 
        model = Product
        fields = "__all__"

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.price = validated_data.get('price', instance.price)
        instance.description = validated_data.get('descriptions', instance.description)
        instance.images = validated_data.get('descriptions', instance.images)
    
