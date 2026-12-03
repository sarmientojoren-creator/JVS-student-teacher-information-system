from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models


def split_legacy_names(apps, schema_editor):
    Student = apps.get_model("students", "Student")

    for student in Student.objects.all().iterator():
        parts = (student.name or "").split()

        student.first_name = parts[0] if parts else ""
        student.middle_name = " ".join(parts[1:-1]) if len(parts) > 2 else ""
        student.last_name = parts[-1] if len(parts) > 1 else ""

        student.save(
            update_fields=["first_name", "middle_name", "last_name"]
        )


def combine_names(apps, schema_editor):
    Student = apps.get_model("students", "Student")

    for student in Student.objects.all().iterator():
        student.name = " ".join(
            part
            for part in (
                student.first_name,
                student.middle_name,
                student.last_name,
            )
            if part
        )
        student.save(update_fields=["name"])


class Migration(migrations.Migration):
    dependencies = [
        ("students", "0003_student_student_id_student_year_level"),
    ]

    operations = [
        migrations.AddField(
            model_name="student",
            name="first_name",
            field=models.CharField(max_length=100, null=True),
        ),
        migrations.AddField(
            model_name="student",
            name="middle_name",
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name="student",
            name="last_name",
            field=models.CharField(max_length=100, null=True),
        ),
        migrations.RunPython(split_legacy_names, combine_names),
        migrations.RemoveField(
            model_name="student",
            name="name",
        ),
        migrations.AlterField(
            model_name="student",
            name="first_name",
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name="student",
            name="middle_name",
            field=models.CharField(blank=True, max_length=100),
        ),
        migrations.AlterField(
            model_name="student",
            name="last_name",
            field=models.CharField(max_length=100),
        ),
        migrations.AlterField(
            model_name="student",
            name="year_level",
            field=models.IntegerField(
                default=1,
                validators=[
                    MinValueValidator(1),
                    MaxValueValidator(4),
                ],
            ),
        ),
    ]