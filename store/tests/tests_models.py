from django.test import TestCase

from store.models import Product, Category, Collection
from users.models import NewUser

class TestCategoryModel(TestCase):
    
    def setUp(self):
        self.data1 = Category.objects.create(name='django', slug='django')

    def test_category_model_entry(self):
        """
        Test Category model data insertion/types/field attributes
        """
        data = self.data1
        self.assertTrue(isinstance(data, Category))

    def test_category_model_entry(self):
        """
        Test Category model return name
        """
        data = self.data1
        self.assertEqual(str(data), 'django')


class TestCollectionModel(TestCase):
    
    def setUp(self):
        self.data1 = Collection.objects.create(name='django', slug='django')

    def test_collection_model_entry(self):
        """
        Test Collection model data insertion/types/field attributes
        """
        data = self.data1
        self.assertTrue(isinstance(data, Collection))

    def test_collection_model_entry(self):
        """
        Test Collection model return name
        """
        data = self.data1
        self.assertEqual(str(data), 'django')


class TestProductModel(TestCase):

    def setUp(self):
        Category.objects.create(name='django', slug='django')
        Collection.objects.create(name='django', slug='django')
        NewUser.objects.create_user(email='test@user.com', user_name='Sopman', first_name='Sopuru', password='password')
        self.data1 = Product.objects.create(category_id=1, name='django beginners', added_by_id=1, 
                                            slug='django-beginners', price='20.99', description='A new book',
                                            stock='2', image='django')
        
    def test_products_model_entry(self):
        """
        Test Product model data insertion/types/field attributes
        """
        data = self.data1
        self.assertTrue(isinstance(data, Product))
        self.assertEqual(str(data), 'django beginners')

    def test_price_with_currency(self):
        data = self.data1
        self.assertEqual(data.price_with_currency(), '$20.99')
