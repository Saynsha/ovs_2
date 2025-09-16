from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings
import django.utils.timezone


class Migration(migrations.Migration):

    dependencies = [
        ('elections', '0003_add_voting_window'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='election',
            name='election_type',
            field=models.CharField(max_length=20, choices=[('single_choice', 'Single Choice'), ('multiple_choice', 'Multiple Choice'), ('ranked_choice', 'Ranked Choice')], default='single_choice'),
        ),
        migrations.AddField(
            model_name='election',
            name='visibility',
            field=models.CharField(max_length=10, choices=[('public', 'Public'), ('private', 'Private')], default='public'),
        ),
        migrations.AddField(
            model_name='election',
            name='created_by',
            field=models.ForeignKey(null=True, blank=True, related_name='created_elections', on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='election',
            name='max_votes_per_voter',
            field=models.IntegerField(default=1),
        ),
        migrations.AddField(
            model_name='election',
            name='require_confirmation',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='election',
            name='is_active',
            field=models.BooleanField(default=True),
        ),
        migrations.AddField(
            model_name='election',
            name='created_at',
            field=models.DateTimeField(auto_now_add=True, default=django.utils.timezone.now),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='election',
            name='updated_at',
            field=models.DateTimeField(auto_now=True, default=django.utils.timezone.now),
            preserve_default=False,
        ),
    ]



