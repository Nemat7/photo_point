# сервис для отправки уведомлений через Телеграм, Email, SMS
class NotificationSender:
    def __init__(self):
        self.services = self._setup_services()

    def _setup_services(self):
        # создаем обработчики в нужном порядке
        telegram = TelegramService()
        email = EmailService()
        sms = SMSService()

        # настраиваем цепочку Телеграм -> Email -> SMS
        telegram.next_service = email
        email.next_service = sms

        return telegram

    def send(self, user, text):
        print(f"Пытаемся отправить: '{text}'")
        return self.services.try_send(user, text)


# базовый класс для всех сервисов отправки
class MessageService:
    def __init__(self):
        self.next_service = None

    def try_send(self, user, text):
        # пытаемся отправить текущим способом
        if self._send(user, text):
            print(f"✓ Отправлено через {self.name}")
            return True

        # если не получилось пробуем следующий способ
        if self.next_service:
            print(f"✗ {self.name} не сработал, пробуем другой способ...")
            return self.next_service.try_send(user, text)

        print("Все способы не сработали")
        return False

    def _send(self, user, text):
        # этот метод будет переопределен в каждом сервисе
        pass


# для Телеграм
class TelegramService(MessageService):
    def __init__(self):
        super().__init__()
        self.name = "Telegram"

    def _send(self, user, text):
        if not user.telegram:
            return False

        try:
            # здесь будет реальная отправка в Телеграм
            print(f"Отправляем в Telegram: {text}")
            return True
        except:
            return False


# для Email
class EmailService(MessageService):
    def __init__(self):
        super().__init__()
        self.name = "Email"

    def _send(self, user, text):
        if not user.email:
            return False

        try:
            print(f"Отправляем email: {text}")
            return True
        except:
            return False


# для SMS
class SMSService(MessageService):
    def __init__(self):
        super().__init__()
        self.name = "SMS"

    def _send(self, user, text):
        if not user.phone:
            return False

        try:
            print(f"Отправляем SMS: {text}")
            return True
        except:
            return False


# модель пользователя
class User:
    def __init__(self, name, telegram=None, email=None, phone=None):
        self.name = name
        self.telegram = telegram
        self.email = email
        self.phone = phone


# пример использования
if __name__ == "__main__":
    # создаем сервис отправки
    sender = NotificationSender()

    # тестовые пользователи
    user1 = User("Немат", telegram="@anna", email="nemat@gmail.com", phone="+992931111111")
    user2 = User("Борис", email="boris@gmail.com")

    # отправляем уведомления
    print("=== Первый пользователь ===")
    sender.send(user1, "Ваш заказ готов к выдаче")

    print("\n=== Второй пользователь ===")
    sender.send(user2, "Напоминание о встрече")