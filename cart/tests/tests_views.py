from django.test import TestCase
from django.urls import reverse

from users.models import NewUser
from store.models import Product, Category, Collection

class TestCartView(TestCase):
    def setUp(self):
        Category.objects.create(name='django', slug='django')
        Collection.objects.create(name='django', slug='django')
        NewUser.objects.create_user(email='test@user.com', user_name='Sopman', first_name='Sopuru', password='password')
        Product.objects.create(category_id=1, name='django beginners', added_by_id=1, 
                                slug='django-beginners', price='20.99', description='A new book',
                                stock='10', image='django')
        Product.objects.create(category_id=1, name='django intermediate', added_by_id=1, 
                                slug='django-intermediate', price='20.99', description='A new book',
                                stock='10', image='django')
        Product.objects.create(category_id=1, name='django master', added_by_id=1, 
                                slug='django-master', price='20.99', description='A new book',
                                stock='10', image='django')
        self.client.post(
            reverse('cart:cart_add'), {"productid": 1, "productqty": 1, "action": "post"}, xhr=True)
        self.client.post(
            reverse('cart:cart_add'), {"productid": 2, "productqty": 2, "action": "post"}, xhr=True)
        
    def test_cart_url(self):
        """
        Test homepage response status
        """
        response = self.client.get(reverse('cart:cart_summary'))
        self.assertEqual(response.status_code, 200)

    def test_cart_add(self):
        """
        Test adding items to the cart
        """
        response = self.client.post(
            reverse('cart:cart_add'), {"productid": 3, "productqty": 1, "action": "post"}, xhr=True)
        self.assertEqual(response.json(), {'qty': 4})
        response = self.client.post(
            reverse('cart:cart_add'), {"productid": 2, "productqty": 1, "action": "post"}, xhr=True)
        self.assertEqual(response.json(), {'qty': 3})

    def test_cart_delete(self):
        """
        Test deleting items from the cart
        """
        response = self.client.post(
            reverse('cart:cart_delete'), {"productid": 2, "action": "post"}, xhr=True)
        self.assertEqual(response.json(), {'qty': 1, 'subtotal': '20.99', 'total': '32.49'})

    def test_cart_update(self):
        """
        Test updating items from the cart
        """
        response = self.client.post(
            reverse('cart:cart_update'), {"productid": 2, "productqty": 3, "action": "post"}, xhr=True)
        self.assertEqual(response.json(), {'qty': 4, 'subtotal': '83.96', 'total': '95.46', 'itemtotal': '62.97'})
        response = self.client.post(
            reverse('cart:cart_update'), {"productid": 4, "productqty": 1, "action": "post"}, xhr=True)
        self.assertEqual(response.json(), {'qty': 4, 'subtotal': '83.96', 'total': '95.46', 'itemtotal': 0})
