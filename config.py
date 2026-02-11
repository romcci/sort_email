# Существующие константы
# IMAP_HOST = 'imap.yandex.ru'
# from main import platform
# if platform == "yandex":
#     IMAP_HOST = 'imap.yandex.ru'
# elif platform == "mail":
#     IMAP_HOST = 'imap.mail.ru'

IMAP_PORT = 993

# Добавляем переменные для хранения учетных данных
IMAP_HOST = None
_EMAIL_LOGIN = None
_EMAIL_PASSWORD = None

def set_credentials(platform, login, password):
    global IMAP_HOST, _EMAIL_LOGIN, _EMAIL_PASSWORD
    IMAP_HOST = platform
    _EMAIL_LOGIN = login
    _EMAIL_PASSWORD = password

def get_credentials():
    return IMAP_HOST, _EMAIL_LOGIN, _EMAIL_PASSWORD
