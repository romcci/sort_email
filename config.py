# Существующие константы
IMAP_HOST = 'imap.yandex.ru'
IMAP_PORT = 993

# Добавляем переменные для хранения учетных данных
_EMAIL_LOGIN = None
_EMAIL_PASSWORD = None

def set_credentials(login, password):
    global _EMAIL_LOGIN, _EMAIL_PASSWORD
    _EMAIL_LOGIN = login
    _EMAIL_PASSWORD = password

def get_credentials():
    return _EMAIL_LOGIN, _EMAIL_PASSWORD
