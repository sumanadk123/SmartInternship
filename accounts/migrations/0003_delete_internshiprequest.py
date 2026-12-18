
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_internshiprequest'),
        ('internships', '0001_initial'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[],
            state_operations=[
                migrations.DeleteModel(
                    name='InternshipRequest',
                ),
            ],
        ),
    ]
