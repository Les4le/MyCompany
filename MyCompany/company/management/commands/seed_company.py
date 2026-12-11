from datetime import date
from django.core.management.base import BaseCommand
from company.models import Department, Employee, Project, Task, Client

class Command(BaseCommand):
    help = "Adds demonstration data to the company database"

    def handle(self, *args, **options):
        it, _ = Department.objects.get_or_create(name="ІТ-відділ", defaults={"description":"Розробка цифрових продуктів","location":"Київ"})
        sales, _ = Department.objects.get_or_create(name="Відділ продажів", defaults={"description":"Робота з клієнтами та партнерами","location":"Одеса"})
        design, _ = Department.objects.get_or_create(name="Дизайн-відділ", defaults={"description":"UX/UI та графічний дизайн","location":"Львів"})
        Employee.objects.get_or_create(email="olena.koval@mycompany.ua", defaults={"first_name":"Олена","last_name":"Коваль","position":"Керівниця проєктів","department":it})
        Employee.objects.get_or_create(email="andrii.melnyk@mycompany.ua", defaults={"first_name":"Андрій","last_name":"Мельник","position":"Python-розробник","department":it})
        Employee.objects.get_or_create(email="maria.bondar@mycompany.ua", defaults={"first_name":"Марія","last_name":"Бондар","position":"Менеджерка з продажів","department":sales})
        p1, _ = Project.objects.get_or_create(name="Корпоративний портал", defaults={"description":"Створення внутрішнього порталу компанії","start_date":date(2026,1,15),"status":"active"})
        p2, _ = Project.objects.get_or_create(name="CRM для клієнтів", defaults={"description":"Автоматизація взаємодії з клієнтами","start_date":date(2026,3,1),"status":"planned"})
        Task.objects.get_or_create(title="Підготувати структуру бази даних", project=p1, defaults={"status":"done","due_date":date(2026,2,10)})
        Task.objects.get_or_create(title="Створити макет головної сторінки", project=p1, defaults={"status":"in_progress","due_date":date(2026,12,20)})
        Task.objects.get_or_create(title="Описати вимоги CRM", project=p2, defaults={"status":"new","due_date":date(2027,1,15)})
        Client.objects.get_or_create(email="office@nova.ua", defaults={"company_name":"ТОВ «Нова»","contact_name":"Ірина Савчук","phone":"+380 44 555 01 01"})
        Client.objects.get_or_create(email="hello@bright.ua", defaults={"company_name":"Bright Studio","contact_name":"Дмитро Лисенко","phone":"+380 48 555 02 02"})
        self.stdout.write(self.style.SUCCESS("Demo company data created (or already existed)."))
