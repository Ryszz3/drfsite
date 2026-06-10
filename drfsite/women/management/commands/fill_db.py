from django.core.management.base import BaseCommand
from women.models import Women, Category


class Command(BaseCommand):
    help = 'Fill database with test data'

    def handle(self, *args, **options):
        cat1, _ = Category.objects.get_or_create(name='Актрисы')
        cat2, _ = Category.objects.get_or_create(name='Певицы')
        cat3, _ = Category.objects.get_or_create(name='Модели')

        Women.objects.get_or_create(
            title='Анджелина Джоли',
            defaults={
                'content': 'Американская актриса, режиссёр и сценаристка.',
                'cat': cat1,
            }
        )
        Women.objects.get_or_create(
            title='Мерил Стрип',
            defaults={
                'content': 'Американская актриса, обладательница множества наград.',
                'cat': cat1,
            }
        )
        Women.objects.get_or_create(
            title='Леди Гага',
            defaults={
                'content': 'Американская певица, автор песен и актриса.',
                'cat': cat2,
            }
        )
        Women.objects.get_or_create(
            title='Бейонсе',
            defaults={
                'content': 'Американская певица, автор песен и актриса.',
                'cat': cat2,
            }
        )
        Women.objects.get_or_create(
            title='Миранда Керр',
            defaults={
                'content': 'Австралийская супермодель.',
                'cat': cat3,
            }
        )

        self.stdout.write(self.style.SUCCESS('Test data has been filled successfully'))
