from django.test import TestCase
from restaurant.models import MenuItem

class MenuTes(TestCase):
    def test_get_item(self):
        item = MenuItem(title='Pizza', price=10.99, inventory=5)
        self.assertEqual(item.get_item(), 'Pizza : 10.99')