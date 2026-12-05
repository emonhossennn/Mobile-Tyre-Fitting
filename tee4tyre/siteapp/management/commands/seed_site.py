from django.core.management.base import BaseCommand
from siteapp.models import Business,Service,Area,Review
from siteapp.content import BUSINESS,service_dicts,area_dicts,REVIEWS
class Command(BaseCommand):
    help='Create initial content without overwriting existing edits.'
    def handle(self,*args,**kwargs):
        Business.objects.get_or_create(pk=1,defaults=BUSINESS)
        for model,items in [(Service,service_dicts()),(Area,area_dicts())]:
            for n,item in enumerate(items):
                item=dict(item); item.pop('url'); slug=item.pop('slug'); model.objects.get_or_create(slug=slug,defaults={**item,'order':n})
        for n,(name,quote) in enumerate(REVIEWS): Review.objects.get_or_create(name=name,defaults={'quote':quote,'order':n,'published':True})
        self.stdout.write(self.style.SUCCESS('Initial content ready; WhatsApp is configured for new business records; supplied reviews are visible; verify permission before live launch. Existing business settings are preserved.'))
