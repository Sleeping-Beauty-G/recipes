from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
}

def recipe(request, dish):
    # Получаем рецепт по названию
    recipe_data = DATA.get(dish)

    # Если рецепта нет — вернём пустой словарь
    if not recipe_data:
        recipe_data = {}

    # Получаем servings (по умолчанию 1)
    servings = int(request.GET.get('servings', 1))

    # Умножаем ингредиенты на количество порций
    scaled_recipe = {
        ingredient: amount * servings
        for ingredient, amount in recipe_data.items()
    }

    context = {
        'recipe': scaled_recipe
    }

    return render(request, 'calculator/index.html', context)



