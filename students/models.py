from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField(
        max_length=100,
        unique=True,
        null=True,
        blank=True,
    )
    year_level = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(4)],
    )
    student_id = models.CharField(
        max_length=20,
        unique=True,
        null=True,
    )

    def __str__(self):
        full_name = " ".join(
            part
            for part in (self.first_name, self.middle_name, self.last_name)
            if part
        )
        return f"{self.student_id or 'No ID'} ({full_name})"