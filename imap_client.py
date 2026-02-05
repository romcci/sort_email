import imaplib
import ssl

class ImapClient:
    def __init__(self, host='imap.yandex.ru', port=993):
        # Инициализация параметров подключения
        self.host = host
        self.port = port
        self.mail = None

    def connect(self, username, password):
        try:
            # Создаем SSL контекст с проверкой сертификатов
            context = ssl.create_default_context()
            
            # Подключаемся к серверу
            self.mail = imaplib.IMAP4_SSL(host=self.host, port=self.port, ssl_context=context)
            
            # Авторизируемся
            self.mail.login(username, password)
            
            # Выбираем почтовый ящик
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
    # Замените на ваши учетные данные
    client.connect('larom97@yandex.ru', 'xmzmttjmymfaigwh')
    client.disconnect()
