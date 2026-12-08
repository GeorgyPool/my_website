from .models import Product


class ServiceAllCategoryProduct:

    @staticmethod
    def get_all_product_category(category_id):
        product = Product.objects.filter(category_id=category_id)

        if not product:
            return None

        return product
