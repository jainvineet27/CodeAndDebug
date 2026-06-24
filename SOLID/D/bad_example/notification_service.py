from sms_service import SMSService
from email_service import EmailService


class NotificationService:
    def __init__(self):
        self.sms_service = SMSService()
        self.email_service = EmailService()

    def notifyByEmail(self, message):
        self.email_service.send(message)

    def notifyBySMS(self, message):
        self.sms_service.send(message)


ns = NotificationService()
ns.notifyByEmail("Hello Email service")
