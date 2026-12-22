from django.core.cache import cache
from django.test import TestCase
from django.urls import reverse

from .models import Cart, Category, Product, Users


class ShopAndSecurityTests(TestCase):
    def setUp(self):
        cache.clear()
        self.category = Category.objects.create(name="Elektronika", slug="elektronika")
        self.active_product = Product.objects.create(
            category=self.category,
            title="Smartfon X1",
            price="2400000.00",
            stock=3,
            specs={"Rang": "Qora", "Xotira": "256 GB"},
            is_active=True,
        )
        self.inactive_product = Product.objects.create(
            category=self.category,
            title="Yashirin mahsulot",
            price="100000.00",
            is_active=False,
        )
        self.user = Users.objects.create_user(
            username="+998901234567",
            first_name="Ali",
            last_name="Valiyev",
            password="StrongPassword123!",
        )

    def test_frontend_crud_routes_disabled(self):
        for path in [
            "/products/create/",
            f"/products/{self.active_product.pk}/edit/",
            f"/products/{self.active_product.pk}/delete/",
        ]:
            response = self.client.get(path)
            self.assertEqual(response.status_code, 404)

    def test_product_list_and_search(self):
        response = self.client.get(reverse("product_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Smartfon X1")
        self.assertNotContains(response, "Yashirin mahsulot")

        search_resp = self.client.get(reverse("product_list"), {"q": "Smartfon"})
        self.assertEqual(search_resp.status_code, 200)
        self.assertContains(search_resp, "Smartfon X1")

    def test_inactive_product_hidden_from_non_staff(self):
        resp = self.client.get(reverse("product_detail", args=[self.inactive_product.pk]))
        self.assertEqual(resp.status_code, 404)

        self.client.force_login(self.user)
        resp_user = self.client.get(reverse("product_detail", args=[self.inactive_product.pk]))
        self.assertEqual(resp_user.status_code, 404)

    def test_profile_requires_login_and_updates_safely(self):
        anon_resp = self.client.get(reverse("profile"))
        self.assertEqual(anon_resp.status_code, 302)
        self.assertIn(reverse("login"), anon_resp.url)

        self.client.force_login(self.user)
        resp = self.client.get(reverse("profile"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Ali Valiyev")

        post_resp = self.client.post(
            reverse("profile"),
            {
                "first_name": "Vali",
                "last_name": "Aliyev",
                "email": "vali@example.uz",
                "is_staff": "on",
                "is_superuser": "on",
            },
        )
        self.assertEqual(post_resp.status_code, 302)
        self.user.refresh_from_db()
        self.assertEqual(self.user.first_name, "Vali")
        self.assertEqual(self.user.email, "vali@example.uz")
        self.assertFalse(self.user.is_staff)
        self.assertFalse(self.user.is_superuser)

    def test_register_rejects_weak_password(self):
        resp = self.client.post(
            reverse("register"),
            {
                "first_name": "Jasur",
                "last_name": "Karimov",
                "username": "+998907778899",
                "password": "123",
                "password_confirm": "123",
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(Users.objects.filter(username="+998907778899").exists())

    def test_login_rate_limiting(self):
        for _ in range(5):
            self.client.post(
                reverse("login"),
                {"username": "+998901234567", "password": "WrongPassword!"},
            )
        locked_resp = self.client.post(
            reverse("login"),
            {"username": "+998901234567", "password": "StrongPassword123!"},
        )
        self.assertEqual(locked_resp.status_code, 200)
        self.assertContains(locked_resp, "Juda ko&#x27;p muvaffaqiyatsiz urinish")

    def test_product_specs_and_cart_flow(self):
        detail_resp = self.client.get(reverse("product_detail", args=[self.active_product.pk]))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, "Mahsulot xususiyatlari")
        self.assertContains(detail_resp, "256 GB")

        self.client.force_login(self.user)
        add_resp = self.client.post(
            reverse("add_to_cart"),
            {"product_id": self.active_product.pk, "count": 2},
        )
        self.assertRedirects(add_resp, reverse("cart_detail"))

        cart_item = Cart.objects.get(user=self.user, product=self.active_product)
        self.assertEqual(cart_item.count, 2)

        # Increment within stock
        self.client.post(reverse("update_cart_item", args=[cart_item.pk]), {"action": "inc"})
        cart_item.refresh_from_db()
        self.assertEqual(cart_item.count, 3)

        # Cannot exceed stock (3)
        self.client.post(reverse("update_cart_item", args=[cart_item.pk]), {"action": "inc"})
        cart_item.refresh_from_db()
        self.assertEqual(cart_item.count, 3)

        # Another user cannot modify this cart item
        other_user = Users.objects.create_user(
            username="+998909998877",
            first_name="Olim",
            last_name="Karimov",
            password="StrongPassword123!",
        )
        self.client.force_login(other_user)
        idor_resp = self.client.post(reverse("remove_from_cart", args=[cart_item.pk]))
        self.assertEqual(idor_resp.status_code, 404)
        self.assertTrue(Cart.objects.filter(pk=cart_item.pk).exists())
