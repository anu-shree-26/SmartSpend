from django.core.management.base import BaseCommand
from finance.models import Category


class Command(BaseCommand):
    help = 'Create default income and expense categories'

    def handle(self, *args, **kwargs):

        categories = [
            ('Salary', 'INCOME'),
            ('Freelancing', 'INCOME'),
            ('Business', 'INCOME'),
            ('Other Income', 'INCOME'),

            ('Food', 'EXPENSE'),
            ('Travel', 'EXPENSE'),
            ('Shopping', 'EXPENSE'),
            ('Entertainment', 'EXPENSE'),
            ('Bills', 'EXPENSE'),
            ('Gifts', 'EXPENSE'),
        ]

        for name, category_type in categories:
            Category.objects.get_or_create(
                name=name,
                type=category_type,
                user=None
            )

        self.stdout.write(
            self.style.SUCCESS('Default categories created successfully!')
        )