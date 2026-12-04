from django.urls import path
from .views import (CategoryListView, 
                    TransactionListCreateView, 
                    TransactionDetailView,
                    BudgetListCreateView,
                    BudgetDetailView,
                    DashboardSummaryView,
                    MonthlyAnalyticsView,
                    CategoryAnalyticsView,
                    BudgetUsageView,
                    TransactionCSVExportView
                    )

urlpatterns = [
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('transactions/', TransactionListCreateView.as_view(), name='transaction-list'),
    path('transactions/<int:pk>/', TransactionDetailView.as_view(), name='transaction-detail'),
    path('budgets/', BudgetListCreateView.as_view(), name='budget-list'),
    path('budgets/<int:pk>/', BudgetDetailView.as_view(), name='budget-detail'),
    path('dashboard/summary/',DashboardSummaryView.as_view(),name='dashboard-summary'),
    path('analytics/monthly/',MonthlyAnalyticsView.as_view(),name='monthly-analytics'),
    path('analytics/categories/',CategoryAnalyticsView.as_view(),name='category-analytics'),
    path('budgets/usage/',BudgetUsageView.as_view(),name='budget-usage'),
    path('reports/transactions.csv',TransactionCSVExportView.as_view(),name='transaction-csv-export'),
]   