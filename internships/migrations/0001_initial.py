
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(

            database_operations=[],

            state_operations=[
                migrations.CreateModel(
                    name='InternshipRequest',
                    fields=[
                        (
                            'id',
                            models.BigAutoField(
                                auto_created=True,
                                primary_key=True,
                                serialize=False,
                                verbose_name='ID'
                            )
                        ),
                        (
                            'company_name',
                            models.CharField(max_length=200)
                        ),
                        (
                            'position',
                            models.CharField(max_length=200)
                        ),
                        (
                            'status',
                            models.CharField(
                                choices=[
                                    ('Pending', 'Pending'),
                                    ('Approved', 'Approved'),
                                    ('Rejected', 'Rejected')
                                ],
                                default='Pending',
                                max_length=20
                            )
                        ),
                        (
                            'created_at',
                            models.DateTimeField(auto_now_add=True)
                        ),
                        (
                            'reviewed_at',
                            models.DateTimeField(
                                blank=True,
                                null=True
                            )
                        ),
                        (
                            'reviewed_by',
                            models.ForeignKey(
                                blank=True,
                                null=True,
                                on_delete=django.db.models.deletion.SET_NULL,
                                related_name='reviewed_requests',
                                to=settings.AUTH_USER_MODEL
                            )
                        ),
                        (
                            'student',
                            models.ForeignKey(
                                on_delete=django.db.models.deletion.CASCADE,
                                related_name='internship',
                                to=settings.AUTH_USER_MODEL
                            )
                        ),
                    ],
                    options={
                        'db_table': 'accounts_internshiprequest',
                    },
                ),
            ],
        ),
    ]
