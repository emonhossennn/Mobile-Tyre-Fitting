from django.db import migrations

# Frozen service catalogue for the client-approved navigation update.
SERVICES = [('01',
  'Mobile Tyre Fitting',
  'mobile-tyre-fitting',
  'A replacement tyre fitted at your home, workplace or another safe location.',
  'Need a new tyre without visiting a garage? Tell us your location, tyre size and vehicle '
  'details. We will confirm suitable options, stock and the total cost before arranging '
  'attendance.\n'
  '\n'
  'Our mobile service is designed to help drivers across London, whether a tyre is worn, damaged '
  'or flat.'),
 ('02',
  'Mobile Tyre Repair',
  'mobile-tyre-repair',
  'Help with punctures and flat tyres, subject to a safety assessment.',
  'Not every puncture can be safely repaired. We assess the damage and tyre condition before '
  'advising whether repair or replacement is appropriate.\n'
  '\n'
  'If you are in an unsafe location, prioritise your safety and contact the appropriate emergency '
  'or recovery service.'),
 ('03',
  'Mobile Tyre Replacement',
  'mobile-tyre-replacement',
  'Arrange a replacement tyre at a suitable location across London.',
  'For a planned tyre replacement, tell us your tyre size, vehicle and postcode. We can discuss '
  'suitable replacement options and availability before arranging a visit.\n'
  '\n'
  'If you need urgent help, use our emergency tyre replacement service.'),
 ('04',
  'Emergency Tyre Replacement',
  'emergency-tyre-replacement',
  'Unexpected tyre trouble? Call to arrange mobile assistance.',
  'A damaged tyre can interrupt your day or night. Contact Tee4Tyre with your postcode, vehicle '
  'and tyre size so we can check availability and discuss replacement options.\n'
  '\n'
  'Arrival depends on location, traffic, stock and technician availability.'),
 ('05',
  'Locking Nut Removal',
  'locking-nut-removal',
  'Contact us for help with a missing or damaged locking wheel nut key.',
  'If a locking wheel nut prevents a wheel from being removed, tell us your vehicle details and '
  'the condition of the nut. We will confirm whether we can assist and discuss the quote before '
  'attending.\n'
  '\n'
  'Availability depends on the wheel and locking nut type.'),
 ('06',
  'Onsite Tyre Fitting',
  'onsite-tyre-fitting',
  'Arrange tyre fitting at your home, workplace or another suitable site.',
  'Tell us where the vehicle is parked and what access is available. We will discuss suitable tyre '
  'options and confirm whether onsite fitting can be arranged.\n'
  '\n'
  'A safe working area and suitable access are required.'),
 ('07',
  'Premium Tyre Service',
  'premium-tyre-service',
  'Ask our team about premium tyre options for your vehicle.',
  'Share your tyre size, vehicle details and preferred tyre specifications. We can discuss '
  'available options and pricing before arranging fitting.\n'
  '\n'
  'Tyre brands and stock are subject to confirmation.'),
 ('08',
  'Jump Start',
  'jump-start',
  'Assistance when a flat battery leaves your vehicle unable to start.',
  'Tell us the vehicle type and what happened when you tried to start it. We can discuss whether a '
  'mobile jump start is suitable. A jump start may not resolve an underlying battery or charging '
  'fault.'),
 ('09',
  'Battery Supply and Fitting',
  'battery-replacement',
  'Mobile replacement for a failing vehicle battery.',
  'If your vehicle struggles to start, contact us with its make, model and registration or battery '
  'details. We will discuss compatible replacement options and confirm pricing and availability '
  'before attending.'),
 ('10',
  'Emergency Fuel Supply',
  'emergency-fuel-delivery',
  'Run out of fuel? Contact us for availability and safe assistance.',
  'Let us know your location, vehicle and correct fuel type. We will confirm whether assistance '
  'can be arranged. Do not attempt to refuel in an unsafe roadside location.')]

def expand_services(apps, schema_editor):
    Service = apps.get_model("siteapp", "Service")
    db = schema_editor.connection.alias
    for order, (icon, title, slug, summary, body) in enumerate(SERVICES):
        obj, created = Service.objects.using(db).get_or_create(
            slug=slug, defaults={"title": title, "summary": summary,
                "body": body, "icon": icon, "order": order, "published": True}
        )
        if not created:
            # Preserve existing content, SEO metadata and publication status.
            obj.title, obj.order, obj.icon = title, order, icon
            obj.save(using=db, update_fields=["title", "order", "icon"])

class Migration(migrations.Migration):
    dependencies = [("siteapp", "0003_populate_content")]
    operations = [migrations.RunPython(expand_services, migrations.RunPython.noop)]
