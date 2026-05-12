from rest_framework import serializers
from dashboard.models import Transaction, Category

class CategorySerializer(serializers.ModelSerializer):
    class Image:
        model = Category
        fields = '__all__'

class TransactionSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name')

    class Meta:
        model = Transaction
        fields = ['id', 'amount', 'description', 'date', 'type', 'category', 'category_name']

