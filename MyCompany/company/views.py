from dataclasses import dataclass
from django.shortcuts import render


@dataclass
class TeamMember:
    name: str
    role: str
    experience: int


@dataclass
class CompanyFact:
    label: str
    value: str


@dataclass
class Contact:
    country: str
    city: str
    email: str


# Складний словник із колекціями об'єктів користувацьких класів.
COMPANY_DATA = {
    'team': [
        TeamMember('Олена Коваль', 'Директорка', 12),
        TeamMember('Андрій Мельник', 'Технічний керівник', 9),
        TeamMember('Марія Бондар', 'Менеджерка проєктів', 7),
    ],
    'facts': [
        CompanyFact('Рік заснування', '2015'),
        CompanyFact('Реалізовані проєкти', '48'),
        CompanyFact('Країни партнерства', '3'),
    ],
    'contacts': [
        Contact('Україна', 'Київ', 'ua@example.com'),
        Contact('Франція', 'Париж', 'fr@example.com'),
        Contact('Австрія', 'Відень', 'at@example.com'),
    ],
}

PAGE_DATA = {
    'home': {
        'title': 'Головна сторінка',
        'subtitle': 'Ласкаво просимо до нашої компанії',
        'description': 'Ми створюємо сучасні рішення, розвиваємо партнерства та допомагаємо клієнтам втілювати їхні ідеї.',
        'items': [
            {'title': 'Наша місія', 'text': 'Поєднувати досвід, технології та відповідальний підхід.'},
            {'title': 'Наш підхід', 'text': 'Працювати прозоро, уважно до деталей і потреб клієнтів.'},
        ],
    },
    'news': {
        'title': 'Новини',
        'subtitle': 'Останні новини компанії',
        'description': 'Читайте про важливі події, оновлення та нові проєкти нашої команди.',
        'items': [
            {'title': 'Новий етап розвитку', 'text': 'Ми продовжуємо вдосконалювати послуги та впроваджувати сучасні рішення.'},
            {'title': 'Команда зростає', 'text': 'До наших проєктів долучаються нові фахівці.'},
            {'title': 'Нові партнерства', 'text': 'Розширюємо співпрацю з партнерами в Європі.'},
        ],
    },
    'management': {
        'title': 'Керівництво компанії',
        'subtitle': 'Люди, які ведуть нас уперед',
        'description': 'Наша команда керівників координує роботу та розвиток компанії.',
        'items': [],
    },
    'about': {
        'title': 'Про компанію',
        'subtitle': 'Хто ми і чим займаємося',
        'description': 'Ми — команда фахівців, яка цінує якість, довіру та довгострокову співпрацю.',
        'items': [
            {'title': 'Досвід', 'text': 'Працюємо з 2015 року та постійно розвиваємо компетенції.'},
            {'title': 'Цінності', 'text': 'Відкритість, професійність і відповідальність.'},
        ],
    },
    'contacts': {
        'title': 'Контакти',
        'subtitle': 'Зв’яжіться з нами',
        'description': 'Оберіть зручний контакт для вашого регіону.',
        'items': [],
    },
}


def base_context():
    return {
        'company_name': 'Моя компанія',
        'navigation': [
            {'label': 'Головна', 'url': '/'},
            {'label': 'Новини', 'url': '/news/'},
            {'label': 'Керівництво', 'url': '/management'},
            {'label': 'Про компанію', 'url': '/about'},
            {'label': 'Контакти', 'url': '/contacts/'},
            {'label': 'Медіацентр', 'url': '/media/'},
        ],
        'company_facts': COMPANY_DATA['facts'],
        'company_data': COMPANY_DATA,
    }


def page(request, slug, extra=None):
    context = {
        **base_context(),
        **PAGE_DATA[slug],
        'current_page': slug,
        'team_members': COMPANY_DATA['team'] if slug == 'management' else [],
        'contacts': COMPANY_DATA['contacts'] if slug == 'contacts' else [],
    }
    if extra:
        context.update(extra)
    return render(request, 'company/' + slug + '.html', context)


def home(request):
    return page(request, 'home')


def news(request):
    return page(request, 'news')


def management(request):
    return page(request, 'management')


def about(request):
    return page(request, 'about')


def contacts(request):
    return page(request, 'contacts')


def contacts_country(request, country):
    country_map = {'france': 'Франція', 'ukraine': 'Україна', 'austria': 'Австрія'}
    country_name = country_map.get(country.lower(), country.capitalize())
    matching = [
        item for item in COMPANY_DATA['contacts']
        if item.country.lower() == country_name.lower()
    ]
    return page(request, 'contacts', {
        'title': 'Контакти — ' + country_name,
        'subtitle': 'Наше представництво',
        'description': 'Контактна інформація компанії в обраному регіоні.',
        'contacts': matching,
    })


def other_news(request, othernews):
    country_map = {'ukraine': 'Україна', 'france': 'Франція', 'austria': 'Австрія'}
    country_name = country_map.get(othernews.lower(), othernews.capitalize())
    return page(request, 'news', {
        'title': 'Новини — ' + country_name,
        'subtitle': 'Новини регіону',
        'description': 'Інформація про новини в обраному регіоні.',
    })
