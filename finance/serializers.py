from rest_framework import serializers
from .models import Category, Transaction, Budget


class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = ['id', 'name', 'type']

class TransactionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Transaction
        fields = [
            'id',
            'amount',
            'type',
            'category',
            'date',
            'description',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Amount must be greater than zero."
            )
        return value

    def validate(self, data):
        category = data.get('category')
        transaction_type = data.get('type')

        request = self.context.get('request')

        if category and request:
            if category.user is not None and category.user != request.user:
                raise serializers.ValidationError(
                    "You cannot use another user's category."
                )

            if not category.is_active:
                raise serializers.ValidationError(
                    "This category is inactive."
                )

            if category.type != transaction_type:
                raise serializers.ValidationError(
                    "Category type must match transaction type."
                )

        return data

class BudgetSerializer(serializers.ModelSerializer):

    class Meta:
        model = Budget
        fields = [
            'id',
            'category',
            'month',
            'year',
            'limit_amount',
            'created_at'
        ]
        read_only_fields = ['id', 'created_at']

    def validate_limit_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Budget amount must be greater than zero."
            )
        return value

    def validate_month(self, value):
        if value < 1 or value > 12:
            raise serializers.ValidationError(
                "Month must be between 1 and 12."
            )
        return value

    def validate_year(self, value):
        if value < 2000 or value > 2100:
            raise serializers.ValidationError(
                "Enter a valid budget year."
            )
        return value

    def validate(self, data):
        category = data.get(
            'category',
            self.instance.category if self.instance else None
        )

        request = self.context.get('request')

        if category and request:
            if category.user is not None and category.user != request.user:
                raise serializers.ValidationError(
                    "You cannot use another user's category."
                )

            if category.type != 'EXPENSE':
                raise serializers.ValidationError(
                    "Budgets can only be created for expense categories."
                )

            if not category.is_active:
                raise serializers.ValidationError(
                    "This category is inactive."
                )

        if request:
            month = data.get(
                'month',
                self.instance.month if self.instance else None
            )

            year = data.get(
                'year',
                self.instance.year if self.instance else None
            )

            duplicate = Budget.objects.filter(
                user=request.user,
                category=category,
                month=month,
                year=year
            )

            if self.instance:
                duplicate = duplicate.exclude(pk=self.instance.pk)

            if duplicate.exists():
                raise serializers.ValidationError(
                    "A budget already exists for this category and month."
                )

        return data