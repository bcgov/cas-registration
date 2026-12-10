from django.db import migrations

def add_solution_gas(apps, schema_editor):
    FuelType = apps.get_model('reporting', 'FuelType')
    FuelType.objects.create(
        name="Solution Gas",
        unit="Sm^3",
        classification="Non-biomass",
    )

def reverse_add_solution_gas(apps, schema_editor):
    FuelType = apps.get_model('reporting', 'FuelType')
    FuelType.objects.filter(name="Solution Gas", unit="Sm^3").delete()


class Migration(migrations.Migration):

    dependencies = [
        ('reporting', '0228_thread_fk_from_facility_to_facility_report'),
    ]

    operations = [migrations.RunPython(add_solution_gas, reverse_add_solution_gas)]
