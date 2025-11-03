from django.shortcuts import render
from .models import Contact

def contact_list(request):
    """
    Функциональное представление для отображения всех контактов
    """
    # Получаем все контакты из базы данных
    contacts = Contact.objects.all()
    
    # Создаем контекст для передачи данных в шаблон
    context = {
        'contacts': contacts,
        'title': 'Адресная книга - Все контакты'
    }
    
    # Рендерим шаблон с передачей контекста
    return render(request, 'contacts/contact_list.html', context)