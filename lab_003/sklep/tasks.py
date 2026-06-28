import time
from celery import shared_task

@shared_task
def wyslij_powiadomienie(user_email, username):
    print(f"[CELERY] Rozpoczynam procedurę wysyłania e-maila do {username}...")
    time.sleep(5)
    print(f"[CELERY] E-mail wysłany na adres: {user_email}.")
    return f"Wysłano do {username}"