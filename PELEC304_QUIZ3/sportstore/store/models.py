from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price in Philippine Pesos (PHP)"
    )
    image = models.ImageField(upload_to='products/')
    is_featured = models.BooleanField(
        default=False,
        help_text="Should this product be featured on the landing page?"
    )

    @property
    def price_in_peso(self):
        """Formats the price with the Peso sign and comma separators."""
        return f"₱{self.price:,.2f}"

    def __str__(self):
        return self.name