from django.test import TestCase
from LittleLemonAPI.models import MenuItem
from LittleLemonAPI.serializers import MenuItemSerializer
class MenuViewTest(TestCase):
    def setUp(self):
        MenuItem.objects.create(title = "Pasta", price = 90, inventory = 30)
        MenuItem.objects.create(title = "Couscous", price = 80, inventory = 12)
        MenuItem.objects.create(title = "Tiramisu", price = 50, inventory = 20)
    def test_getall(self):
        menuitems = MenuItem.objects.all()
        serialized_menuitems = MenuItemSerializer(menuitems, many = True)
        resp = self.client.get('/api/tests/')
        self.assertEqual(serialized_menuitems.data, resp.data)
