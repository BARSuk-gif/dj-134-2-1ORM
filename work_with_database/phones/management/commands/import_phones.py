import csv
from datetime import datetime
from django.core.management.base import BaseCommand
from phones.models import Phone


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument(
            'csv_file',
            type=str,
            help='Path to CSV file'
        )

    def handle(self, *args, **options): 
        csv_file = options['csv_file']       
        with open(csv_file, 'r', encoding='utf-8') as file:
            phones = list(csv.DictReader(file, delimiter=';'))

        for phone_data in phones:
            
            phone = Phone.objects.create(
                id=int(phone_data['id']),
                name=phone_data['name'],
                price=int(phone_data['price']),
                image=phone_data['image'],
                release_date=datetime.strptime(phone_data['release_date'], '%Y-%m-%d').date(),
                lte_exists=phone_data['lte_exists'].lower() == 'true',
            )           

            self.stdout.write(
                self.style.SUCCESS(f'Успешно импортированный телефон: {phone.name} (slug: {phone.slug})')             )
