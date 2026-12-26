from django.db import migrations


def seed_categories(apps, schema_editor):
    Category = apps.get_model("equipment", "EquipmentCategory")
    categories = [
        ("Tractors", "tractors", "fa-tractor"),
        ("Harvesters", "harvesters", "fa-wheat-awn"),
        ("Rotavators", "rotavators", "fa-gears"),
        ("Cultivators", "cultivators", "fa-seedling"),
        ("Water Pumps", "water-pumps", "fa-faucet-drip"),
        ("Sprayers", "sprayers", "fa-spray-can-sparkles"),
        ("Seed Drills", "seed-drills", "fa-sitemap"),
        ("Agricultural Tools", "agricultural-tools", "fa-toolbox"),
    ]
    for name, slug, icon in categories:
        Category.objects.get_or_create(slug=slug, defaults={"name": name, "icon": icon})


def remove_categories(apps, schema_editor):
    Category = apps.get_model("equipment", "EquipmentCategory")
    Category.objects.filter(slug__in=[
        "tractors", "harvesters", "rotavators", "cultivators",
        "water-pumps", "sprayers", "seed-drills", "agricultural-tools",
    ]).delete()


class Migration(migrations.Migration):
    dependencies = [("equipment", "0001_initial")]
    operations = [migrations.RunPython(seed_categories, remove_categories)]
