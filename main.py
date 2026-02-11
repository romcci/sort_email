from imap_client import ImapClient
from parser import fetch_and_parse_emails
from sorter import EmailSorter

def print_emails(email_list):
    """
    Функция для вывода писем в консоль
    """
    if not email_list:
        print("Нет писем для отображения.")
        return

    for i, email in enumerate(email_list, 1):
        print(f"Письмо №{i}")
        print(f"  От: {email['sender']}")
        print(f"  Тема: {email['subject']}")
        print(f"  Дата: {email['date']}")
        print(f"  Тело (первые 300 символов):")
        print(f"    {email['body'][:300]}...")
        print("-" * 50)
        print()

def main():


    
    while True:
        platform = input("Какая почта вас интересует: ")
        if (platform == "yandex") or (platform == "mail"):
            platform = "imap." + platform + ".ru"
            print(platform)
            break
        else: 
            print("Неверный ввод названия платформы")
            
    login = input("Введите логин: ")
    password = input("Введите пароль: ")
    
    try:
        count = int(input("Введите количество писем для парсинга: "))
    except ValueError:
        print("Ошибка: количество должно быть числом!")
        return

    # Сохраняем введенные данные в конфиг
    from config import set_credentials
    set_credentials(platform, login, password)
    # Инициализация клиента и получение писем
    client = ImapClient()
    if not client.connect():
        print("Не удалось подключиться к почте.")
        return
    
    emails = fetch_and_parse_emails(client, count=count)
    sorter = EmailSorter(emails)
    
    while True:
        try:
            sign = int(input("""
Выберите действие:
1 — Показать письма
2 — Отсортировать по дате
0 — Выход
Ваш выбор: """))
            
            match sign:
                case 1:
                    print("\n...Показать письма\n")
                    print_emails(emails)
                    print(f"Количество писем: {len(emails)}")
                    
                case 2:
                    print("\nСортировка по дате...\n")
                    sorted_emails = sorter.sort_by_date()
                    print_emails(sorted_emails)
                    
                case 0:
                    print("\nВыход из программы")
                    client.disconnect()
                    break
                    
                case _:
                    print("Неверный выбор. Попробуйте снова.")
                    
        except ValueError:
            print("Ошибка: введите корректное целое число!")

if __name__ == "__main__":
    main()
