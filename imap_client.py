import imaplib
import ssl
from config import IMAP_PORT, get_credentials

class ImapClient:
    def __init__(self):
        # Используем константы из config.py
        self.host = None
        self.port = IMAP_PORT
        self.mail = None
    def connect(self):
        try:
            self.host, login, password = get_credentials()  # Получаем учетные данные
            if not self.host:
                raise ValueError("Хост не задан")
            # Остальной код остается без изменений
            context = ssl.create_default_context()
            self.mail = imaplib.IMAP4_SSL(host=self.host, port=self.port, ssl_context=context)
            self.mail.login(login, password)  # Используем полученные данные
            self.mail.select('inbox')
            print("почта подключена!")
            return True
        except Exception as e:
            print(f"что-то пошло не так... Ошибка: {str(e)}")
            return False

    def disconnect(self):
        if self.mail:
            self.mail.logout()

# Пример использования (можно закомментировать после тестирования)
if __name__ == "__main__":
    client = ImapClient()
    client.connect()
    client.disconnect()
