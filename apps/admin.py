from django.contrib import admin


from .models import Users, Product, ProductImage, Category


admin.site.register(Users)
admin.site.register(ProductImage)
admin.site.register(Product)
admin.site.register(Category)

