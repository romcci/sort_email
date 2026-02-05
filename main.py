from datetime import datetime

def print_emails(email_list):
    if not email_list:  # проверяем, что список не пустой
        print("Нет писем для отображения.")
        return

    for i, email in enumerate(email_list):
        for key, value in email.items():
            print(f"{key}: {value}")
        print()  # пустая строка между письмами

emails = [
    {
        "sender": "boss@yandex.ru",
        "subject": "Отчёт за месяц",
        "date": datetime(2025, 1, 15, 9, 30),
        "body": "Пришли отчёт до конца дня."
    },
    {
        "sender": "shop@ozon.ru",
        "subject": "Ваш чек",
        "date": datetime(2025, 1, 10, 14, 5),
        "body": "Спасибо за покупку!"
    },
    {
        "sender": "friend@gmail.com",
        "subject": "Встреча",
        "date": datetime(2025, 1, 18, 20, 15),
        "body": "Давай увидимся в субботу."
    },
    {
        "sender": "news@vc.ru",
        "subject": "Новости IT",
        "date": datetime(2025, 1, 5, 8, 0),
        "body": "Подборка новостей за неделю."
    },
    {
        "sender": "bank@tinkoff.ru",
        "subject": "Пополнение счёта",
        "date": datetime(2025, 1, 12, 11, 45),
        "body": "Ваш счёт пополнен на 5000₽."
    }
]

while True:
    try:
        sign = int(input("Введите \n 1 — Показать письма \n 2 — Отсортировать по дате \n 0 — Выход \n"))
        match sign:
            case 1:
                print(f"...Показать письма\n")
                print_emails(emails)
                
            case 2:
                print(f"Отсортировать по дате")
                sorted_by_emails = sorted(emails, key=lambda x: x['date'], reverse = True)
                print_emails(sorted_by_emails)
            case 0:
                print("Выход")
                break
    except ValueError:
        print("Ошибка: введите корректное целое число!")

if __name__ == "__main__":
    print("Письма успешно загружены в память.")
    print("Количество писем:", len(emails))