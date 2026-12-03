from django.apps import AppConfig


class StudentsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # default_auto_field specifies the type of primary key to use for models in this app. BigAutoField is a 64-bit integer that automatically increments for each new record.
    name = 'students'

