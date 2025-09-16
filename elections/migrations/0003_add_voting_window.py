from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('elections', '0002_auto_20250808_1125'),
    ]

    operations = [
        migrations.AddField(
            model_name='election',
            name='voting_start_time',
            field=models.TimeField(default='00:00:00'),
        ),
        migrations.AddField(
            model_name='election',
            name='voting_end_time',
            field=models.TimeField(default='23:59:59'),
        ),
    ]


