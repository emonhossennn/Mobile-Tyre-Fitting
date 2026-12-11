from django.test import TestCase,override_settings
from django.core.management import call_command
from .models import Service,Review
class SiteTests(TestCase):
    def test_home(self):
        r=self.client.get('/'); self.assertContains(r,'Flat tyre?'); self.assertContains(r,'07958928033'); self.assertContains(r,'Zee'); self.assertContains(r,'Terry Pace'); self.assertContains(r,'Olidur Rahman'); self.assertContains(r,'All 32'); self.assertContains(r,'https://wa.me/447958928033'); self.assertContains(r,'tel:+447958928033')
    def test_service(self): self.assertContains(self.client.get('/services/mobile-tyre-fitting/'),'Mobile tyre fitting')
    def test_unpublished(self):
        Service.objects.filter(slug='mobile-tyre-fitting').update(published=False); self.assertEqual(self.client.get('/services/mobile-tyre-fitting/').status_code,404)
    def test_reviews_can_be_hidden(self):
        Review.objects.filter(name='Zee').update(published=False); self.assertNotContains(self.client.get('/'),'Zee')
    def test_seed_is_idempotent(self):
        call_command('seed_site'); self.assertEqual(Service.objects.count(),13); self.assertEqual(Review.objects.count(),3)
    def test_listings(self):
        self.assertContains(self.client.get('/services/'),'Battery Supply and Fitting'); self.assertContains(self.client.get('/areas/'),'Hillingdon'); self.assertContains(self.client.get('/areas/'),'City of London')
    @override_settings(SITE_INDEXABLE=True)
    def test_sitemap(self): self.assertContains(self.client.get('/sitemap.xml'),'/services/mobile-tyre-fitting/')
    @override_settings(SITE_INDEXABLE=False)
    def test_staging(self):
        self.assertContains(self.client.get('/robots.txt'),'Disallow: /'); self.assertContains(self.client.get('/'),'noindex,nofollow')
