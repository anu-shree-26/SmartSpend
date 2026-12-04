from rest_framework.generics import ListAPIView,ListCreateAPIView
from .models import Category,Transaction, Budget
from .serializers import CategorySerializer, TransactionSerializer, BudgetSerializer
from django.db import models
from rest_framework.generics import (
    ListAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from decimal import Decimal
from django.db.models.functions import TruncMonth
import csv
from django.http import HttpResponse

class CategoryListView(ListAPIView):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.filter(
            models.Q(user=None) | models.Q(user=self.request.user),
            is_active=True
        )

class TransactionListCreateView(ListCreateAPIView):
    serializer_class = TransactionSerializer

    def get_queryset(self):
        return Transaction.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class TransactionDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = TransactionSerializer

    def get_queryset(self):
        return Transaction.objects.filter(
            user=self.request.user
        )   

class BudgetListCreateView(ListCreateAPIView):
    serializer_class = BudgetSerializer

    def get_queryset(self):
        return Budget.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BudgetDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = BudgetSerializer

    def get_queryset(self):
        return Budget.objects.filter(
            user=self.request.user
        )

class DashboardSummaryView(APIView):

    def get(self, request):

        transactions = Transaction.objects.filter(
            user=request.user
        )

        income = transactions.filter(
            type='INCOME'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

        expenses = transactions.filter(
            type='EXPENSE'
        ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

        balance = income - expenses

        transaction_count = transactions.count()

        return Response({
            'total_income': income,
            'total_expenses': expenses,
            'balance': balance,
            'transaction_count': transaction_count
        })

class MonthlyAnalyticsView(APIView):

    def get(self, request):

        transactions = Transaction.objects.filter(
            user=request.user
        )

        monthly_data = (
            transactions
            .annotate(month=TruncMonth('date'))
            .values('month', 'type')
            .annotate(total=Sum('amount'))
            .order_by('month')
        )

        return Response(monthly_data)

class CategoryAnalyticsView(APIView):

    def get(self, request):

        category_data = (
            Transaction.objects
            .filter(
                user=request.user,
                type='EXPENSE'
            )
            .values('category__name')
            .annotate(total=Sum('amount'))
            .order_by('-total')
        )

        return Response(category_data)

class BudgetUsageView(APIView):

    def get(self, request):

        budgets = Budget.objects.filter(
            user=request.user
        ).select_related('category')

        results = []

        for budget in budgets:

            transactions = Transaction.objects.filter(
                user=request.user,
                type='EXPENSE',
                date__month=budget.month,
                date__year=budget.year
            )

            if budget.category:
                transactions = transactions.filter(
                    category=budget.category
                )

            spent = transactions.aggregate(
                total=Sum('amount')
            )['total'] or Decimal('0.00')

            remaining = budget.limit_amount - spent

            usage_percentage = (
                spent / budget.limit_amount
            ) * 100

            results.append({
                'budget_id': budget.id,
                'category': budget.category.name if budget.category else 'Overall',
                'month': budget.month,
                'year': budget.year,
                'limit_amount': budget.limit_amount,
                'spent': spent,
                'remaining': remaining,
                'usage_percentage': round(usage_percentage, 2)
            })

        return Response(results)

class TransactionCSVExportView(APIView):

    def get(self, request):

        transactions = Transaction.objects.filter(
            user=request.user
        ).select_related('category').order_by('-date')

        response = HttpResponse(
            content_type='text/csv'
        )

        response['Content-Disposition'] = (
            'attachment; filename="smartspend_transactions.csv"'
        )

        writer = csv.writer(response)

        writer.writerow([
            'Transaction ID',
            'Date',
            'Type',
            'Category',
            'Amount',
            'Description'
        ])

        for transaction in transactions:
            writer.writerow([
                transaction.id,
                transaction.date,
                transaction.type,
                transaction.category.name,
                transaction.amount,
                transaction.description
            ])

        return response