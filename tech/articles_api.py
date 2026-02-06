from ninja import Router
from .models import Category

router = Router()

@router.get("/categories")
def list_categories(request):
    return [
        {
            "id": c.id,
            "name": c.name,
            "description": c.description,
        }
        for c in Category.objects.all()
    ]
