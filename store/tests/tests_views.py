from importlib import import_module
from unittest import skip

from django.conf import settings
from django.http import HttpRequest
from store.models import Product, Category, Collection
from users.models import NewUser
from django.urls import reverse
from django.test import Client, TestCase

from store.views import all_products

@skip("demostrating skipping")
class TestSkio(TestCase):
    def tes_skip_example(self):
        pass

class TestViewResponse(TestCase):
    def setUp(self):
        self.c = Client()
        Category.objects.create(name='django', slug='django')
        Collection.objects.create(name='django', slug='django')
        NewUser.objects.create_user(email='test@user.com', user_name='Sopman', first_name='Sopuru', password='password')
        Product.objects.create(category_id=1, name='django beginners', added_by_id=1, 
                               slug='django-beginners', price='20.99', description='A new book',
                               stock='2', image='django')

    def test_url_allowed_hosts(self):
        """
        Test allowed hosts
        """
        response = self.c.get('/', HTTP_HOST='sulcy.com')
        self.assertEqual(response.status_code, 400)
        response = self.c.get('/', HTTP_HOST='sulcy.io')
        self.assertEqual(response.status_code, 200)

    def test_product_detail_url(self):
        """
        Test Product response status
        """
        response = self.c.get(reverse('store:product_detail', args=['django-beginners']))
        self.assertEqual(response.status_code, 200)

    def test_category_detail_url(self):
        """
        Test Category response status
        """
        response = self.c.get(reverse('store:category_list', args=['django']))
        self.assertEqual(response.status_code, 200)

    def test_collection_detail_url(self):
        """
        Test Collection response status
        """
        response = self.c.get(reverse('store:collection_list', args=['django']))
        self.assertEqual(response.status_code, 200)

    def test_homepage_html(self):
        """
        Example: code validation, search HTML for text
        """
        request = HttpRequest()
        engine = import_module(settings.SESSION_ENGINE)
        request.session = engine.SessionStore()
        response = all_products(request)
        html = response.content.decode('utf8')
        self.assertTrue(html.startswith('\n<!DOCTYPE html>\n'))
        self.assertEqual(response.status_code, 200)
