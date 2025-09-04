
from django.core.management.base import BaseCommand, CommandError
from django.core import management

class Command(BaseCommand):
    help = "Завантажити демо-дані (категорії + 10 товарів)"

    def handle(self, *args, **options):
        try:
            management.call_command('loaddata', 'products.json')
            self.stdout.write(self.style.SUCCESS("Демо-дані завантажено."))
        except Exception as e:
            raise CommandError(str(e))
