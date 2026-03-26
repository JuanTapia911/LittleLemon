from django.test import TestCase
from restaurant.models import MenuItem

class MenuViewTest(TestCase):
    def test_getall(self):
        item = MenuItem(title='Pizza', price=10.99, inventory=5)
        self.assertEqual(item.get_item(), 'Pizza : 10.99')
        self.assertIsI