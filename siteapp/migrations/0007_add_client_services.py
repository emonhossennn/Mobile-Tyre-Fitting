"""Add three client-requested services without changing existing records."""
from django.db import migrations

SERVICES = (
    {
        "slug": "emergency-tyre-repair",
        "title": "Emergency Tyre Repair",
        "icon": "11",
        "summary": "Urgent help with punctures and flat tyres across London, subject to a tyre safety assessment.",
        "seo_title": "24/7 Emergency Tyre Repair London | Tee4Tyre",
        "seo_description": "Need emergency tyre repair in London? Contact Tee4Tyre for mobile puncture repair or replacement options, available 24/7 subject to safe access.",
        "body": (
            "An unexpected puncture or loss of tyre pressure can leave you unable to continue your journey. Tee4Tyre takes emergency tyre repair enquiries around the clock across Greater London. Call or WhatsApp from a safe place with your location, vehicle details and tyre size if known.\n\n"
            "We assess whether the tyre can safely be repaired or needs replacing. Damage to the sidewall or damage caused by driving on a flat tyre may make a repair unsuitable. We will discuss availability and a quote before arranging attendance."
        ),
    },
    {
        "slug": "roadside-tyre-assistance",
        "title": "Roadside Tyre Assistance",
        "icon": "12",
        "summary": "Mobile assistance for tyre problems that interrupt your journey across Greater London.",
        "seo_title": "24/7 Roadside Tyre Assistance London | Tee4Tyre",
        "seo_description": "Stranded with a flat or damaged tyre in London? Call or WhatsApp Tee4Tyre for roadside tyre assistance, availability and a quote.",
        "body": (
            "If tyre damage interrupts your journey, prioritise getting to a safe location. Do not attempt to inspect a tyre in moving traffic or another dangerous position. If you are in immediate danger, contact the emergency services.\n\n"
            "Tell Tee4Tyre where your vehicle is stopped, the nature of the tyre problem and whether the location offers safe working access. We can discuss mobile tyre fitting, repair or replacement options. Attendance depends on safe access, stock, traffic and technician availability."
        ),
    },
    {
        "slug": "tyre-place-near-me",
        "title": "Tyre Place Near Me",
        "icon": "13",
        "summary": "Looking for a nearby tyre service in London? Ask Tee4Tyre about mobile fitting at your location.",
        "seo_title": "Tyre Place Near Me in London | Mobile Tyres | Tee4Tyre",
        "seo_description": "Searching for a tyre place near you in London? Tee4Tyre offers mobile tyre fitting at suitable locations. Share your postcode to check availability.",
        "body": (
            "Looking for a tyre place near you? Tee4Tyre offers mobile tyre assistance across Greater London, so you may not need to travel to a tyre shop. We can discuss fitting at your home, workplace or another suitable location.\n\n"
            "Use the postcode enquiry tool on this page or call or WhatsApp our team. Share your location, tyre size and vehicle details so we can check coverage, suitable tyre options and availability. This is a mobile service, not a directory of physical tyre shops. We confirm pricing and attendance before arranging a visit."
        ),
    },
)


def add_client_services(apps, schema_editor):
    Service = apps.get_model("siteapp", "Service")
    services = Service.objects.using(schema_editor.connection.alias)
    for order, row in enumerate(SERVICES, start=10):
        defaults = dict(row)
        slug = defaults.pop("slug")
        services.get_or_create(
            slug=slug,
            defaults={**defaults, "order": order, "published": True},
        )


class Migration(migrations.Migration):
    dependencies = [("siteapp", "0006_optimise_area_seo")]
    # Intentionally retain records on reversal to avoid deleting client edits.
    operations = [migrations.RunPython(add_client_services, migrations.RunPython.noop)]
