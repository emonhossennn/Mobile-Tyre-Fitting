from django.db import migrations

def set_confirmed(apps, schema_editor):
    apps.get_model('siteapp', 'Business').objects.filter(whatsapp='', phone_e164='+447958928033').update(whatsapp='447958928033')

class Migration(migrations.Migration):
    dependencies=[('siteapp','0001_initial')]
    operations=[migrations.RunPython(set_confirmed,migrations.RunPython.noop)]
