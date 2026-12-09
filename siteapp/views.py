import json
from xml.etree.ElementTree import Element, SubElement, tostring

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render

from .companies import load_companies
from .content import BUSINESS, FAQS
from .gallery import load_jobs
from .models import Area, Business, Post, Review, Service


def items(model, base):
    return [
        dict(
            title=obj.title,
            slug=obj.slug,
            summary=obj.summary,
            url=f"/{base}/{obj.slug}/",
            icon=getattr(obj, "icon", ""),
        )
        for obj in model.objects.filter(published=True)
    ]


def context(request, title, description, **extra):
    business = Business.objects.first() or BUSINESS
    name = business["name"] if isinstance(business, dict) else business.name
    phone = business["phone_e164"] if isinstance(business, dict) else business.phone_e164
    email = business.get("email", "") if isinstance(business, dict) else getattr(business, "email", "")
    canonical = settings.SITE_URL + request.path
    extra.setdefault(
        "og_image",
        settings.SITE_URL + "/static/tee4tyre/logo.webp",
    )
    extra.setdefault(
        "ga_measurement_id",
        settings.GA_MEASUREMENT_ID if settings.GA_ENABLED else "",
    )

    schema = {
        "@context": "https://schema.org",
        "@type": "AutomotiveBusiness",
        "@id": settings.SITE_URL + "/#business",
        "name": name,
        "url": settings.SITE_URL + "/",
        "telephone": phone,
        "email": email,
        "description": (
            "24/7 mobile tyre fitting, tyre replacement, "
            "puncture repair and roadside assistance "
            "across Greater London."
        ),
        "logo": settings.SITE_URL + "/static/tee4tyre/logo.webp",
        "image": settings.SITE_URL + "/static/tee4tyre/logo.webp",
        "areaServed": {
            "@type": "AdministrativeArea",
            "name": "Greater London",
            "containedInPlace": {
                "@type": "Country",
                "name": "United Kingdom",
            },
        },
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ],
            "opens": "00:00",
            "closes": "23:59",
        },
    }

    # Prevent closing script injection by escaping HTML-sensitive JSON characters.
    schema_json = (
        json.dumps(schema)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

    jobs = load_jobs()
    extra.setdefault("nav_services", items(Service, "services"))
    return dict(
        business=business,
        title=title,
        description=description,
        canonical=canonical,
        indexable=settings.SITE_INDEXABLE and extra.pop("page_indexable", True),
        schema_json=schema_json,
        react_enabled=settings.REACT_ENABLED,
        gallery_available=bool(jobs),
        show_gallery_empty=settings.DEBUG,
        **extra,
    )


def home(request):
    return render(
        request,
        "home.html",
        context(
            request,
            "24/7 Mobile Tyre Fitting London | Tee4Tyre",
            "Need 24/7 mobile tyre fitting in London? Tee4Tyre offers tyre replacement, puncture repair and roadside assistance across Greater London. Call or WhatsApp us",
            services=items(Service, "services"),
            areas=items(Area, "areas"),
            reviews=Review.objects.filter(published=True),
            faqs=FAQS,
            jobs=load_jobs()[:6],
            companies=load_companies(),
        ),
    )


def gallery(request):
    jobs = load_jobs()
    return render(
        request,
        "gallery.html",
        context(
            request,
            "Recent work | Tee4Tyre London",
            "Photos of completed mobile tyre and roadside assistance jobs from Tee4Tyre.",
            jobs=jobs,
            page_indexable=bool(jobs),
        ),
    )


def listing(request, title, description, model, base):
    return render(
        request,
        "listing.html",
        context(
            request,
            title + " | Tee4Tyre",
            description,
            heading=title,
            entries=items(model, base),
        ),
    )


def services(request):
    return listing(
        request,
        "Mobile tyre & roadside services",
        "Explore mobile tyre fitting, repairs and roadside assistance in London.",
        Service,
        "services",
    )


def areas(request):
    return listing(
        request,
        "All London Service Areas | Tee4Tyre",
        "Mobile tyre fitting across all 32 London boroughs and the City of London. Call or WhatsApp for availability.",
        Area,
        "areas",
    )


def blog(request):
    return listing(
        request,
        "Tyre advice",
        "Helpful updates and tyre advice from Tee4Tyre.",
        Post,
        "blog",
    )


def detail(request, model, slug, base):
    o = get_object_or_404(model, slug=slug, published=True)

    cross_links = []
    cross_title = ""
    cross_index_url = ""
    cross_index_label = ""

    if model is Service:
        cross_links = items(Area, "areas")
        cross_title = "Explore our London coverage"
        cross_index_url = "/areas/"
        cross_index_label = "View all London service areas"

    elif model is Area:
        featured_slugs = {
            "mobile-tyre-fitting",
            "mobile-tyre-repair",
            "mobile-tyre-replacement",
            "emergency-tyre-replacement",
        }

        cross_links = [
            i for i in items(Service, "services")
            if i["slug"] in featured_slugs
        ]

        cross_title = f"Mobile tyre services in {o.title}"
        cross_index_url = "/services/"
        cross_index_label = "View all mobile tyre and roadside services"

    return render(
        request,
        "detail.html",
        context(
            request,
            o.seo_title or o.title + " | Tee4Tyre",
            o.seo_description or o.summary,
            heading=o.title,
            intro=o.summary,
            paragraphs=o.body.split("\n\n"),
            related=[
                i for i in items(model, base)
                if i["slug"] != slug
            ],
            cross_links=cross_links,
            cross_title=cross_title,
            cross_index_url=cross_index_url,
            cross_index_label=cross_index_label,
        ),
    )


def service(request, slug):
    return detail(request, Service, slug, "services")


def area(request, slug):
    return detail(request, Area, slug, "areas")


def post(request, slug):
    return detail(request, Post, slug, "blog")


def about(request):
    return render(
        request,
        "detail.html",
        context(
            request,
            "About Tee4Tyre | Mobile tyre assistance London",
            "Learn about Tee4Tyre and our London mobile services.",
            heading="We come to you.",
            intro="Tee4Tyre offers mobile tyre and roadside assistance across London.",
            paragraphs=[
                "We help drivers arrange mobile tyre fitting, repairs, battery services, jump starts and emergency fuel delivery.",
                "Contact our team with your location and vehicle details. We will confirm availability and discuss pricing before attendance.",
            ],
            related=items(Service, "services"),
        ),
    )


def contact(request):
    return render(
        request,
        "contact.html",
        context(
            request,
            "Contact Tee4Tyre | London tyre assistance",
            "Call or WhatsApp Tee4Tyre for mobile tyre assistance and a quote.",
        ),
    )


def privacy(request):
    return render(
        request,
        "detail.html",
        context(
            request,
            "Privacy | Tee4Tyre",
            "Information about contact and privacy.",
            heading="Privacy information",
            intro="Contact Tee4Tyre about the handling of your personal information.",
            paragraphs=[
                "This website provides telephone and email links. WhatsApp opens an external messaging service. The postcode tool prepares an enquiry on your device and does not submit a booking to this website.",
                "For information about how Tee4Tyre handles customer enquiries and service records, contact the business directly. External services have their own privacy terms.",
                'When analytics is enabled, we use Google Analytics '
'with your permission to understand website visits '
'and contact button interactions. Analytics cookies '
'last up to six months in our configuration. You can '
'accept, reject or withdraw analytics consent through '
'Cookie preferences in the website footer.',
            ],
            related=[],
        ),
    )



def robots(request):
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Disallow: /health/",
    ]

    if settings.SITE_INDEXABLE:
        lines.append(
            f"Sitemap: {settings.SITE_URL}/sitemap.xml"
        )

    return HttpResponse(
        "\n".join(lines) + "\n",
        content_type="text/plain"
    )

    


def sitemap(request):
    root = Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    if settings.SITE_INDEXABLE:
        paths = ["/", "/services/", "/areas/", "/about/", "/contact/"]
        if load_jobs():
            paths.append("/gallery/")
        if Post.objects.filter(published=True).exists():
            paths.append("/blog/")
        for model, base in [(Service, "services"), (Area, "areas"), (Post, "blog")]:
            paths += [i["url"] for i in items(model, base)]
        for path in paths:
            SubElement(SubElement(root, "url"), "loc").text = settings.SITE_URL + path
    return HttpResponse(
        tostring(root, encoding="utf-8", xml_declaration=True),
        content_type="application/xml",
    )


def health(request):
    Business.objects.exists()
    return JsonResponse({"status": "ok"})