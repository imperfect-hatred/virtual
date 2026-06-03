# Generated manually for ДЭ «Банкетам.Нет»

from django.db import migrations, models
import django.db.models.deletion


ROOM_MAP = {
    "advanced": "hall",
    "retraining": "restaurant",
    "labor": "summer_veranda",
    "hall": "hall",
    "restaurant": "restaurant",
    "summer_veranda": "summer_veranda",
    "closed_veranda": "closed_veranda",
}

STATUS_MAP = {
    "in_progress": "assigned",
    "completed": "completed",
    "new": "new",
    "assigned": "assigned",
}


def migrate_booking_data(apps, schema_editor):
    BookingRequest = apps.get_model("courses", "CourseRequest")
    for booking in BookingRequest.objects.all():
        booking.room_type = ROOM_MAP.get(booking.room_type, "hall")
        booking.status = STATUS_MAP.get(booking.status, "new")
        booking.save(update_fields=["room_type", "status"])


class Migration(migrations.Migration):

    dependencies = [
        ("courses", "0001_initial"),
    ]

    operations = [
        migrations.RenameField(
            model_name="courserequest",
            old_name="course_kind",
            new_name="room_type",
        ),
        migrations.RenameField(
            model_name="courserequest",
            old_name="start_date",
            new_name="banquet_date",
        ),
        migrations.AlterField(
            model_name="courserequest",
            name="room_type",
            field=models.CharField(
                choices=[
                    ("hall", "Зал"),
                    ("restaurant", "Ресторан"),
                    ("summer_veranda", "Летняя веранда"),
                    ("closed_veranda", "Закрытая веранда"),
                ],
                max_length=32,
                verbose_name="Помещение",
            ),
        ),
        migrations.AlterField(
            model_name="courserequest",
            name="banquet_date",
            field=models.DateField(verbose_name="Дата начала банкета"),
        ),
        migrations.AlterField(
            model_name="courserequest",
            name="status",
            field=models.CharField(
                choices=[
                    ("new", "Новая"),
                    ("assigned", "Банкет назначен"),
                    ("completed", "Банкет завершен"),
                ],
                default="new",
                max_length=24,
                verbose_name="Статус",
            ),
        ),
        migrations.AlterField(
            model_name="courserequest",
            name="user",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.CASCADE,
                related_name="booking_requests",
                to="accounts.user",
            ),
        ),
        migrations.RunPython(migrate_booking_data, migrations.RunPython.noop),
        migrations.RenameModel(
            old_name="CourseRequest",
            new_name="BookingRequest",
        ),
    ]
