import email
from email.header import decode_header
from email.utils import parseaddr, parsedate_to_datetime
import datetime

def parse_email(raw_email):
    """
    Парсит сырое IMAP-письмо в структурированный словарь.
    
    Args:
        raw_email (bytes): Сырое письмо от IMAP-сервера
        
    Returns:
        dict: Структурированные данные письма:
            - sender (str): Отправитель
            - subject (str): Тема
            - date (datetime.datetime): Дата отправки
            - body (str): Тело письма
    """
    # Декодируем байтовую строку в объект сообщения
    msg = email.message_from_bytes(raw_email)
    
    # Извлекаем отправителя
    sender = parseaddr(msg.get('From', ''))[1]
    
    # Декодируем тему письма
    subject = ''
    if msg.get('Subject'):
        decoded_subject = decode_header(msg['Subject'])
        for part, encoding in decoded_subject:
            if isinstance(part, bytes):
                subject += part.decode(encoding or 'utf-8')
            else:
                subject += part
    
    # Парсим дату и преобразуем в datetime
    date_str = msg.get('Date', '')
    date = parsedate_to_datetime(date_str) if date_str else None
    
    # Извлекаем тело письма
    body = ''
    if msg.is_multipart():
        # Если письмо составное, ищем текстовую часть
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            
            # Ищем текстовую часть без вложений
            if content_type == "text/plain" and "attachment" not in content_disposition:
                charset = part.get_content_charset() or 'utf-8'
                try:
                    body = part.get_payload(decode=True).decode(charset)
                except UnicodeDecodeError:
                    # Если не удалось декодировать, пробуем utf-8 с заменой ошибок
                    body = part.get_payload(decode=True).decode('utf-8', errors='replace')
                break
    else:
        # Простое письмо (не составное)
        charset = msg.get_content_charset() or 'utf-8'
        try:
            body = msg.get_payload(decode=True).decode(charset)
        except UnicodeDecodeError:
            body = msg.get_payload(decode=True).decode('utf-8', errors='replace')
    
    return {
        'sender': sender,
        'subject': subject,
        'date': date,
        'body': body.strip()
    }


def fetch_and_parse_emails(imap_client, count=5):
    """
    Получает и парсит заданное количество писем из ящика.
    
    Args:
        imap_client (ImapClient): Экземпляр подключенного клиента IMAP
        count (int): Количество писем для парсинга (по умолчанию 5)
        
    Returns:
        list[dict]: Список структурированных писем
    """
    try:
        # Получаем список ID писем (последние 'count' писем)
        status, messages = imap_client.mail.search(None, 'ALL')
        if status != 'OK':
            print("Не удалось получить список писем")
            return []
        
        email_ids = messages[0].split()[-count:]  # Берём последние 'count' писем
        
        parsed_emails = []
        for email_id in email_ids:
            # Получаем письмо по ID
            status, msg_data = imap_client.mail.fetch(email_id, '(RFC822)')
            if status == 'OK':
                raw_email = msg_data[0][1]  # Сырое содержимое письма
                parsed_email = parse_email(raw_email)
                parsed_emails.append(parsed_email)
        
        return parsed_emails
        
    except Exception as e:
        print(f"Ошибка при получении писем: {e}")
        return []

# Пример использования (можно закомментировать после тестирования)
if __name__ == "__main__":
    from imap_client import ImapClient
    
    client = ImapClient()
    if client.connect():
        emails = fetch_and_parse_emails(client, count=5)
        for i, email in enumerate(emails, 1):
            print(f"\n--- Письмо {i} ---")
            print(f"Отправитель: {email['sender']}")
            print(f"Тема: {email['subject']}")
            print(f"Дата: {email['date']}")
            print(f"Тело: {email['body'][:200]}...")  # Первые 200 символов тела
        client.disconnect()
