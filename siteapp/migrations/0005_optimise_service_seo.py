"""Improve service page metadata and append useful, service-specific copy."""
from django.db import migrations

# slug: (SEO title, meta description, additional page paragraph)
SERVICE_SEO = {
    "mobile-tyre-fitting": (
        "Mobile Tyre Fitters in London | Tee4Tyre",
        "Need mobile tyre fitters in London? Arrange tyre fitting at your location with Tee4Tyre. Call or WhatsApp for tyre options, availability and a quote.",
        "Before arranging mobile tyre fitting in London, check the tyre size printed on the sidewall and tell us how many tyres need fitting. Share your postcode and whether the vehicle is parked at home, at work or in another safe location. This helps us discuss suitable tyres and confirm whether a mobile visit can be arranged.",
    ),
    "mobile-tyre-repair": (
        "Mobile Tyre Repair & Puncture Repair London | Tee4Tyre",
        "Need mobile puncture repair in London? Tee4Tyre assesses flat and damaged tyres for repair or replacement. Call or WhatsApp to check availability.",
        "When asking about mobile puncture repair in London, describe the damage and whether the tyre has been driven on while flat. A repair is only appropriate if the tyre condition and position of the damage allow it. Sidewall damage or damage caused by driving on a deflated tyre may require replacement instead.",
    ),
    "mobile-tyre-replacement": (
        "Mobile Tyre Replacement London | Tee4Tyre",
        "Arrange mobile tyre replacement across London for worn or damaged tyres. Send Tee4Tyre your postcode and tyre size to discuss stock and pricing.",
        "Planning a mobile tyre change because of wear, age or damage? Tell us which tyres need replacing and share the tyre size, load index and speed rating if known. We can discuss suitable replacements and confirm availability before agreeing a visit. If you are stranded and need immediate assistance, tell us that when you call.",
    ),
    "emergency-tyre-replacement": (
        "24/7 Emergency Tyre Fitting London | Tee4Tyre",
        "Flat tyre in London? Contact Tee4Tyre for 24-hour emergency mobile tyre fitting and replacement. Call or WhatsApp for availability and a quote.",
        "For emergency mobile tyre fitting in London, contact us from a safe place and share your postcode or location, vehicle make and tyre size if you can check it safely. Explain whether the vehicle is stranded or can be moved safely. We will discuss available assistance and an estimated arrival time; attendance depends on traffic, stock and safe access.",
    ),
    "locking-nut-removal": (
        "Locking Wheel Nut Removal London | Tee4Tyre",
        "Lost or damaged your locking wheel nut key? Contact Tee4Tyre for mobile locking wheel nut removal enquiries across London. Ask for availability.",
        "If a missing or damaged locking wheel nut key is stopping a tyre change, send your vehicle make and model and, if possible, a clear photograph of the affected nut. This helps us assess the enquiry and discuss whether removal is suitable. Avoid forcing the nut with unsuitable tools, as this can damage the wheel or fastener.",
    ),
    "onsite-tyre-fitting": (
        "Tyres Fitted at Home or Work in London | Tee4Tyre",
        "Arrange onsite tyre fitting at your home or workplace in London. Call or WhatsApp Tee4Tyre to discuss access, tyre options and availability.",
        "For planned onsite tyre fitting at home or work, tell us whether the vehicle is on a driveway, in a car park or at another suitable site. Let us know about access restrictions, height limits and available working space before arranging attendance. This service is intended for convenient fitting without a separate garage visit, where safe access is available.",
    ),
    "premium-tyre-service": (
        "Premium Tyre Fitting London | Tee4Tyre",
        "Looking for premium tyres in London? Ask Tee4Tyre about suitable tyre brands, specifications, stock and mobile fitting options for your vehicle.",
        "When comparing premium tyres, consider the manufacturer's recommended size, load and speed ratings, driving needs and the tyre label information for wet grip, rolling resistance and external noise. Share your preferred brand or specification with us so we can discuss suitable options. Brand availability and pricing must be confirmed before fitting.",
    ),
    "jump-start": (
        "Mobile Car Jump Start Service London | Tee4Tyre",
        "Car won't start in London? Contact Tee4Tyre for mobile jump start assistance. Call or WhatsApp with your vehicle details and location.",
        "If your car will not start, tell us whether the dashboard lights come on, whether you hear clicking and whether the battery has recently gone flat. Share the vehicle type and your location so we can discuss suitable assistance. A jump start may not solve an underlying battery, starter or charging-system problem.",
    ),
    "battery-replacement": (
        "Mobile Car Battery Supply & Fitting London | Tee4Tyre",
        "Need a mobile car battery replacement in London? Tee4Tyre can discuss compatible battery options, fitting availability and a quote by phone or WhatsApp.",
        "For mobile car battery fitting, let us know the vehicle make, model and year, and whether it has a stop-start system. If you already know the battery specification, share that too. Compatibility and any vehicle-specific fitting requirements should be confirmed before choosing a replacement battery.",
    ),
    "emergency-fuel-delivery": (
        "Emergency Fuel Delivery London | Tee4Tyre",
        "Run out of fuel in London? Contact Tee4Tyre for emergency fuel supply enquiries. Share your location and correct fuel type to check availability.",
        "When requesting emergency fuel delivery in London, confirm whether your vehicle requires petrol or diesel and provide your exact location from a safe place. We can discuss whether fuel assistance is available and safe to arrange. If you suspect that the wrong fuel has been added, tell us instead of attempting to restart the vehicle.",
    ),
}


def optimise_service_seo(apps, schema_editor):
    Service = apps.get_model("siteapp", "Service")
    db = schema_editor.connection.alias
    services = Service.objects.using(db)
    missing = sorted(set(SERVICE_SEO) - set(services.filter(slug__in=SERVICE_SEO).values_list("slug", flat=True)))
    if missing:
        raise RuntimeError("Missing service pages: " + ", ".join(missing) + ". Apply the service catalogue migration first.")
    for slug, (title, description, paragraph) in SERVICE_SEO.items():
        service = services.get(slug=slug)
        service.seo_title = title
        service.seo_description = description
        body = service.body or ""
        if paragraph not in body:
            service.body = (body.rstrip() + "\n\n" + paragraph).strip()
        service.save(using=db, update_fields=["seo_title", "seo_description", "body"])


class Migration(migrations.Migration):
    dependencies = [("siteapp", "0004_expand_services")]
    operations = [migrations.RunPython(optimise_service_seo)]
