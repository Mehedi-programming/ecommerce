from .models import *
from .serializers import *
from apps.accounts.models import User
from rest_framework import status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.authentication import authenticate
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.decorators import api_view, authentication_classes, permission_classes


# Create your views here.
@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def category_create(request):
    serializer = CategorySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def category_list(request):
        categories = Category.objects.all()
        serializers = CategorySerializer(categories, many=True)
        return Response({"data": serializers.data}, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def sub_category_created(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    serializer = SubCategorySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data.get('subcategory_name')
    subcategory = SubCategory.objects.filter(subcategory_name=data)
    if subcategory:
        return Response ({"error": "This data sub-category exists."}, status=status.HTTP_400_BAD_REQUEST)
    serializer.save(category=category)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def product_create(request, sub_cat_id):
    sub_category = get_object_or_404(SubCategory, id=sub_cat_id)
    serializer = ProductSerializer(sub_category, data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save(sub_category=sub_category)
    return Response (serializer.data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def product_create(request, sub_cat_id):
    sub_category = SubCategory.objects.get(id=sub_cat_id)
    serializer = ProductSerializer(sub_category, data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save(sub_category=sub_category)
    return Response (serializer.data, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
@authentication_classes([JWTAuthentication])
def product_review(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    review_obj = Product_review.objects.filter(user=request.user, product=product)
    