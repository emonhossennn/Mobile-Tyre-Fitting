"""Update the five existing London area pages without changing their URLs."""
from django.db import migrations

# Existing area slug: (SEO title, meta description, additional page copy).
# Keep the original summaries and borough lists intact.
AREA_SEO = {
    "central-london": (
        "24/7 Mobile Tyre Fitting Central London | Tee4Tyre",
        "Need mobile tyre fitting in Central London? Call Tee4Tyre for puncture repair or emergency tyre replacement in Westminster, Camden and nearby areas.",
        "Need mobile tyre fitting in Central London, whether in the City of London, Westminster or elsewhere in the area? Share your exact postcode and vehicle location. If you are parked on a busy street, in a private car park or at a workplace, tell us about access and parking restrictions. We can discuss repair or replacement options, tyre stock and a suitable place to work before arranging attendance. Call or WhatsApp us at any time for availability and a quote.",
    ),
    "north-london": (
        "24/7 Mobile Tyre Fitting North London | Tee4Tyre",
        "Arrange mobile tyre fitting or puncture repair in North London, including Barnet, Enfield and Haringey. Call or WhatsApp Tee4Tyre for availability.",
        "For mobile tyre fitting in North London, tell us whether you need an urgent replacement or a planned tyre change at home or work. If the vehicle is parked on a driveway or in a residential car park, let us know whether there is enough space to work safely. Send your tyre size and the number of tyres you need so we can discuss suitable options and confirm stock. We also take enquiries for battery fitting and jump starts across the area.",
    ),
    "east-london": (
        "24/7 Mobile Tyre Fitting East London | Tee4Tyre",
        "Flat tyre in East London? Contact Tee4Tyre for mobile tyre fitting and repair in Newham, Hackney, Tower Hamlets and nearby areas. Ask for a quote.",
        "A puncture or damaged tyre can interrupt a journey across East London. Whether you are near a workplace, at home or in a safe parking area, tell us your location, vehicle model and the condition of the tyre. Explain whether the tyre has been driven on while flat, as this may affect whether repair is possible. Contact Tee4Tyre for a mobile puncture repair or replacement enquiry; the appropriate service depends on the tyre assessment, stock and safe access.",
    ),
    "south-london": (
        "24/7 Mobile Tyre Fitting South London | Tee4Tyre",
        "Need mobile tyre fitting in South London? Contact Tee4Tyre for repairs and replacement in Croydon, Bromley, Greenwich and other southern boroughs.",
        "If you need emergency tyre replacement in South London, provide your postcode and the exact place where your vehicle is stopped. We can discuss assistance for a flat or damaged tyre as well as planned fitting at your home or workplace. If you are unsure which tyre specification you need, share the size and ratings shown on the sidewall when it is safe to do so. Our team will discuss the available options and quote before agreeing a visit.",
    ),
    "west-london": (
        "24/7 Mobile Tyre Fitting West London | Tee4Tyre",
        "Get mobile tyre fitting and roadside assistance in West London, including Ealing, Hounslow and Hillingdon. Call or WhatsApp Tee4Tyre for a quote.",
        "For mobile tyre replacement in West London, let us know your preferred tyre specification, the vehicle make and your location. If you are in a business park, hotel car park or another managed site, check that mobile vehicle work is permitted and explain any access restrictions. We can discuss planned fitting, urgent tyre assistance or other roadside service enquiries. Availability and arrival estimates depend on the location, traffic and stock.",
    ),
}


def optimise_area_seo(apps, schema_editor):
    Area = apps.get_model("siteapp", "Area")
    db = schema_editor.connection.alias
    areas = Area.objects.using(db)
    missing = sorted(set(AREA_SEO) - set(areas.filter(slug__in=AREA_SEO).values_list("slug", flat=True)))
    if missing:
        raise RuntimeError("Missing coverage pages: " + ", ".join(missing))
    for slug, (title, description, paragraph) in AREA_SEO.items():
        area = areas.get(slug=slug)
        area.seo_title = title
        area.seo_description = description
        body = area.body or ""
        if paragraph not in body:
            area.body = (body.rstrip() + "\n\n" + paragraph).strip()
        area.save(using=db, update_fields=["seo_title", "seo_description", "body"])


class Migration(migrations.Migration):
    dependencies = [("siteapp", "0005_optimise_service_seo")]
    operations = [migrations.RunPython(optimise_area_seo)]
