import csv
from django.core.management.base import BaseCommand
from phones.models import Phone
from django.utils.dateparse import parse_date
from django.core.exceptions import ValidationError


class Command(BaseCommand):
    help = 'Импорт телефонов из CSV файла'

    def add_arguments(self, parser):
        parser.add_argument(
            'file_path',
            type=str,
            help='Путь к CSV файлу для импорта'
        )

    def handle(self, *args, **options):
        file_path = options['file_path']

        try:
            with open(file_path, 'r', encoding='utf-8') as csvfile:
                phone_reader = csv.DictReader(csvfile, delimiter=';')

                for row_number, row in enumerate(phone_reader,
                                                 start=2):  # начинаем с 2, так как первая строка - заголовок
                    try:
                        # Валидация и преобразование данных
                        name = row.get('name', '').strip()
                        if not name:
                            raise ValidationError('Название телефона не может быть пустым')

                        price = row.get('price')
                        try:
                            price = int(price)
                            if price <= 0:
                                raise ValueError
                        except (ValueError, TypeError):
                            raise ValidationError(f'Некорректная цена: {price}')

                        image = row.get('image', '').strip()
                        if not image:
                            raise ValidationError('Ссылка на изображение не может быть пустой')

                        release_date = row.get('release_date')
                        try:
                            release_date = parse_date(release_date)
                            if not release_date:
                                raise ValueError
                        except ValueError:
                            raise ValidationError(f'Некорректная дата выпуска: {release_date}')

                        lte_exists = row.get('lte_exists', '').strip().lower()
                        if lte_exists not in ['true', 'false']:
                            raise ValidationError('Поле LTE должно быть true или false')
                        lte_exists = (lte_exists == 'true')

                        # Создание объекта
                        phone = Phone.objects.create(
                            name=name,
                            price=price,
                            image=image,
                            release_date=release_date,
                            lte_exists=lte_exists
                        )

                        self.stdout.write(
                            self.style.SUCCESS(f'Успешно импортирован телефон {name} (строка {row_number})'))

                    except Exception as e:
                        self.stderr.write(
                            self.style.ERROR(
                                f'Ошибка при импорте телефона в строке {row_number}: {str(e)}'
                            )
                        )

        except FileNotFoundError:
            self.stderr.write(
                self.style.ERROR(
                    f'Файл не найден: {file_path}'
                )
            )
        except Exception as e:
            self.stderr.write(
                self.style.ERROR(
                    f'Критическая ошибка при импорте: {str(e)}'
                )
            )
