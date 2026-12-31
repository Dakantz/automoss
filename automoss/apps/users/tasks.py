from ...celery import app
from celery.utils.log import get_task_logger
from django.core.mail import EmailMultiAlternatives
#from django.conf import settings
logger = get_task_logger(__name__)


@app.task(name='Email')
def send_emails(from_email, recipients, subject, body, html):
    """ Send list of emails """

    # Create emails for each recipient
    for recipient in recipients:
        email = EmailMultiAlternatives(
            subject=subject,
            from_email=from_email,
            to=[recipient],
            body=body
        )
        email.attach_alternative(html, "text/html")
 #       logger.error(
 #           "SMTP settings inside Celery worker: HOST=%s PORT=%s TLS=%r SSL=%r",
 #           settings.EMAIL_HOST,
 #           settings.EMAIL_PORT,
 #           settings.EMAIL_USE_TLS,
 #           settings.EMAIL_USE_SSL,
 #       )
        email.send(fail_silently=True)
