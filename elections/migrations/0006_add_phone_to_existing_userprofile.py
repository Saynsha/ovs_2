from django.db import migrations, models


def add_phone_column(apps, schema_editor):
    # Add column only if it doesn't exist
    connection = schema_editor.connection
    with connection.cursor() as cursor:
        columns = [row[1] for row in cursor.execute("PRAGMA table_info(elections_userprofile)")]
        if 'phone' not in columns:
            cursor.execute("ALTER TABLE elections_userprofile ADD COLUMN phone varchar(20) DEFAULT ''")


class Migration(migrations.Migration):

    dependencies = [
        ('elections', '0005_add_missing_election_fields'),
    ]

    operations = [
        migrations.RunPython(add_phone_column, migrations.RunPython.noop),
    ]



