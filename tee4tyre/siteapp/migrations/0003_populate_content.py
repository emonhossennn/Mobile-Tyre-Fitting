from django.db import migrations

BUSINESS = {'email': 'tee4tyre24.7@gmail.com',
 'hours': '24 hours a day, 7 days a week',
 'name': 'Tee4Tyre',
 'phone': '07958928033',
 'phone_e164': '+447958928033',
 'profile_url': 'https://www.google.com/search?q=TEE4TYRE+Limited',
 'whatsapp': '447958928033'}
SERVICES = [{'body': 'Need a new tyre without visiting a garage? Tell us your location, '
          'tyre size and vehicle details. We will confirm suitable options, '
          'stock and the total cost before arranging attendance.\n'
          '\n'
          'Our mobile service is designed to help drivers across London, '
          'whether a tyre is worn, damaged or flat.',
  'icon': '01',
  'slug': 'mobile-tyre-fitting',
  'summary': 'A replacement tyre fitted at your home, workplace or another '
             'safe location.',
  'title': 'Mobile tyre fitting'},
 {'body': 'Not every puncture can be safely repaired. We assess the damage and '
          'tyre condition before advising whether repair or replacement is '
          'appropriate.\n'
          '\n'
          'If you are in an unsafe location, prioritise your safety and '
          'contact the appropriate emergency or recovery service.',
  'icon': '02',
  'slug': 'mobile-tyre-repair',
  'summary': 'Help with punctures and flat tyres, subject to a safety '
             'assessment.',
  'title': 'Mobile tyre repair'},
 {'body': 'A damaged tyre can interrupt your day or night. Contact Tee4Tyre '
          'with your postcode, vehicle and tyre size so we can check '
          'availability and discuss replacement options.\n'
          '\n'
          'Arrival depends on location, traffic, stock and technician '
          'availability.',
  'icon': '03',
  'slug': 'emergency-tyre-replacement',
  'summary': 'Unexpected tyre trouble? Call to arrange mobile assistance.',
  'title': 'Emergency tyre replacement'},
 {'body': 'If your vehicle struggles to start, contact us with its make, model '
          'and registration or battery details. We will discuss compatible '
          'replacement options and confirm pricing and availability before '
          'attending.',
  'icon': '04',
  'slug': 'battery-replacement',
  'summary': 'Mobile replacement for a failing vehicle battery.',
  'title': 'Battery supply & fitting'},
 {'body': 'Tell us the vehicle type and what happened when you tried to start '
          'it. We can discuss whether a mobile jump start is suitable. A jump '
          'start may not resolve an underlying battery or charging fault.',
  'icon': '05',
  'slug': 'jump-start',
  'summary': 'Assistance when a flat battery leaves your vehicle unable to '
             'start.',
  'title': 'Jump start'},
 {'body': 'Let us know your location, vehicle and correct fuel type. We will '
          'confirm whether assistance can be arranged. Do not attempt to '
          'refuel in an unsafe roadside location.',
  'icon': '06',
  'slug': 'emergency-fuel-delivery',
  'summary': 'Run out of fuel? Contact us for availability and safe '
             'assistance.',
  'title': 'Emergency fuel delivery'}]
AREAS = [{'body': 'We cover Central London, including City of London, Westminster, '
          'Camden, Islington, Kensington & Chelsea.\n'
          '\n'
          'Tell us the exact location and any parking or access restrictions. '
          'We will confirm a suitable attendance location and availability.',
  'slug': 'central-london',
  'summary': 'City of London · Westminster · Camden · Islington · Kensington & '
             'Chelsea',
  'title': 'Central London'},
 {'body': 'We cover North London, including Barnet, Enfield, Haringey, Harrow, '
          'Waltham Forest.\n'
          '\n'
          'Whether you are at home, at work or in a safe stopping place, share '
          'your postcode and tyre size so we can check stock and attendance '
          'options.',
  'slug': 'north-london',
  'summary': 'Barnet · Enfield · Haringey · Harrow · Waltham Forest',
  'title': 'North London'},
 {'body': 'We cover East London, including Hackney, Tower Hamlets, Newham, '
          'Redbridge, Barking & Dagenham, Havering.\n'
          '\n'
          'Contact our team with your vehicle details and the location of the '
          'damaged tyre. We will confirm the available options and quote.',
  'slug': 'east-london',
  'summary': 'Hackney · Tower Hamlets · Newham · Redbridge · Barking & '
             'Dagenham · Havering',
  'title': 'East London'},
 {'body': 'We cover South London, including Southwark, Lambeth, Lewisham, '
          'Greenwich, Bexley, Bromley, Croydon, Sutton, Merton, Wandsworth, '
          'Kingston upon Thames, Richmond upon Thames.\n'
          '\n'
          'If a flat tyre interrupts your journey, find a safe place and call '
          'us. We can discuss the appropriate service and availability.',
  'slug': 'south-london',
  'summary': 'Southwark · Lambeth · Lewisham · Greenwich · Bexley · Bromley · '
             'Croydon · Sutton · Merton · Wandsworth · Kingston upon Thames · '
             'Richmond upon Thames',
  'title': 'South London'},
 {'body': 'We cover West London, including Brent, Ealing, Hammersmith & '
          'Fulham, Hounslow, Hillingdon.\n'
          '\n'
          'For planned or urgent fitting, send your location, vehicle details '
          'and tyre size. We will confirm suitable options before dispatch.',
  'slug': 'west-london',
  'summary': 'Brent · Ealing · Hammersmith & Fulham · Hounslow · Hillingdon',
  'title': 'West London'}]
OLD_AREAS = {'central-london': ('Mobile tyre assistance for drivers in central London.',
                    'Tell us the exact location and any parking or access '
                    'restrictions. We will confirm a suitable attendance '
                    'location and availability.'),
 'east-london': ('Mobile tyre fitting and repair enquiries in East London.',
                 'Contact our team with your vehicle details and the location '
                 'of the damaged tyre. We will confirm the available options '
                 'and quote.'),
 'north-london': ('Tyre fitting and roadside enquiries across North London.',
                  'Whether you are at home, at work or in a safe stopping '
                  'place, share your postcode and tyre size so we can check '
                  'stock and attendance options.'),
 'south-london': ('Mobile tyre assistance across South London.',
                  'If a flat tyre interrupts your journey, find a safe place '
                  'and call us. We can discuss the appropriate service and '
                  'availability.'),
 'west-london': ('Mobile fitting and emergency tyre enquiries in West London.',
                 'For planned or urgent fitting, send your location, vehicle '
                 'details and tyre size. We will confirm suitable options '
                 'before dispatch.')}
REVIEWS = [('Zee',
  'Excellent service, arrived within 18 minutes and very friendly and '
  'professional.'),
 ('Terry Pace', 'Great service had me back on the road in less than an hour …'),
 ('Olidur Rahman',
  'I had the pleasure of meeting Mr. T, who was very personable and '
  'professional and the service was quick and very reasonable. … I would '
  'recommend his quick and fast service.')]
OLD_REVIEWS = {'Olidur Rahman': 'I would recommend his quick and fast service.',
 'Terry Pace': 'Great service had me back on the road in less than an hour …',
 'Zee': 'Excellent service, arrived within 18 minutes and very friendly and '
        'professional.'}

def populate(apps, schema_editor):
    db = schema_editor.connection.alias
    apps.get_model('siteapp', 'Business').objects.using(db).get_or_create(pk=1, defaults=BUSINESS)
    for model_name, rows in [('Service', SERVICES), ('Area', AREAS)]:
        model = apps.get_model('siteapp', model_name)
        for order, row in enumerate(rows):
            data = dict(row); slug = data.pop('slug')
            obj, created = model.objects.using(db).get_or_create(slug=slug, defaults={**data, 'order': order, 'published': True})
            if not created and model_name == 'Area' and (obj.summary, obj.body) == OLD_AREAS.get(slug):
                obj.summary = data['summary']; obj.body = data['body']; obj.save(using=db, update_fields=['summary','body'])
    review = apps.get_model('siteapp', 'Review')
    for order, (name, quote) in enumerate(REVIEWS):
        obj = review.objects.using(db).filter(name=name).order_by('id').first()
        if obj is None:
            review.objects.using(db).create(name=name, quote=quote, order=order, published=True)
        elif obj.quote == OLD_REVIEWS.get(name):
            obj.quote = quote; obj.published = True; obj.save(using=db, update_fields=['quote','published'])

class Migration(migrations.Migration):
    dependencies = [('siteapp', '0002_confirm_whatsapp')]
    operations = [migrations.RunPython(populate, migrations.RunPython.noop)]
