from django.db.models import Sum

from .models import Cart


def cart_summary(request):
    if not getattr(request, "user", None) or not request.user.is_authenticated:
        return {"cart_count": 0}
    total = Cart.objects.filter(user=request.user).aggregate(total=Sum("count"))["total"] or 0
    return {"cart_count": total}
