import pytest
from recipe_classes import Ingredient, Recipe, ShoppingList, DietaryRecipe

# Тесты для Ingredient
def test_ingredient_creation():
    ing = Ingredient("Мука", 500.0, "г")
    assert ing.name == "Мука"
    assert ing.quantity == 500.0
    assert ing.unit == "г"

def test_ingredient_negative_quantity():
    with pytest.raises(ValueError, match="Количество должно быть положительным"):
        Ingredient("Яйца", -10.0, "шт")
    with pytest.raises(ValueError, match="Количество должно быть положительным"):
        Ingredient("Яйца", 0, "шт")

def test_ingredient_str():
    ing = Ingredient("Мука", 500.0, "г")
    assert str(ing) == "Мука: 500.0 г"

def test_ingredient_eq():
    ing1 = Ingredient("Мука", 500.0, "г")
    ing2 = Ingredient("Мука", 100.0, "г")
    ing3 = Ingredient("Масло", 500.0, "г")
    ing4 = Ingredient("Мука", 500.0, "кг")
    
    assert ing1 == ing2
    assert ing1 != ing3
    assert ing1 != ing4

# Тесты для Recipe
def test_recipe_creation():
    ing = Ingredient("Мука", 500.0, "г")
    recipe = Recipe("Пицца Маргарита", [ing])
    assert recipe.title == "Пицца Маргарита"
    assert len(recipe.ingredients) == 1

def test_add_ingredient_new():
    recipe = Recipe("Пицца")
    ing = Ingredient("Мука", 500.0, "г")
    recipe.add_ingredient(ing)
    assert len(recipe) == 1

def test_add_ingredient_existing():
    recipe = Recipe("Пицца")
    ing1 = Ingredient("Мука", 500.0, "г")
    ing2 = Ingredient("Мука", 300.0, "г")
    recipe.add_ingredient(ing1)
    recipe.add_ingredient(ing2)
    assert len(recipe) == 1
    assert recipe.ingredients[0].quantity == 800.0

def test_scale():
    recipe = Recipe("Пицца", [Ingredient("Мука", 500.0, "г")])
    scaled = recipe.scale(2.0)
    
    assert scaled is not recipe
    assert scaled.ingredients[0].quantity == 1000.0
    assert recipe.ingredients[0].quantity == 500.0
    
    with pytest.raises(ValueError):
        recipe.scale(0)
    with pytest.raises(ValueError):
        recipe.scale(-1)

def test_recipe_len():
    recipe = Recipe("Пицца")
    recipe.add_ingredient(Ingredient("Мука", 500.0, "г"))
    recipe.add_ingredient(Ingredient("Сыр", 200.0, "г"))
    recipe.add_ingredient(Ingredient("Мука", 100.0, "г"))
    assert len(recipe) == 2

# Тесты для ShoppingList
def test_add_recipe():
    recipe = Recipe("Пицца", [Ingredient("Мука", 500.0, "г")])
    shopping = ShoppingList()
    shopping.add_recipe(recipe, 2.0)
    
    assert len(shopping._items) == 1
    assert shopping._items[0][0].quantity == 1000.0

def test_add_recipe_invalid_portions():
    recipe = Recipe("Пицца")
    shopping = ShoppingList()
    
    with pytest.raises(ValueError, match="Количество порций должно быть положительным"):
        shopping.add_recipe(recipe, 0)

def test_remove_recipe():
    recipe1 = Recipe("Пицца", [Ingredient("Мука", 500.0, "г")])
    recipe2 = Recipe("Пирог", [Ingredient("Сахар", 200.0, "г")])
    shopping = ShoppingList()
    shopping.add_recipe(recipe1, 1.0)
    shopping.add_recipe(recipe2, 1.0)
    
    assert len(shopping._items) == 2
    shopping.remove_recipe("Пицца")
    assert len(shopping._items) == 1
    assert shopping._items[0][0].name == "Сахар"

def test_get_list_merge_and_sort():
    recipe1 = Recipe("Пицца", [Ingredient("Мука", 500.0, "г")])
    recipe2 = Recipe("Хлеб", [Ingredient("Мука", 300.0, "г"), Ingredient("Дрожжи", 10.0, "г")])
    
    shopping = ShoppingList()
    shopping.add_recipe(recipe1, 1.0)
    shopping.add_recipe(recipe2, 1.0)
    
    result = shopping.get_list()
    assert len(result) == 2
    assert result[0].name == "Дрожжи" or result[1].name == "Дрожжи"
    
    for ing in result:
        if ing.name == "Мука":
            assert ing.quantity == 800.0

def test_shopping_list_add():
    recipe = Recipe("Пицца", [Ingredient("Мука", 500.0, "г")])
    list1 = ShoppingList()
    list2 = ShoppingList()
    list1.add_recipe(recipe, 1.0)
    list2.add_recipe(recipe, 2.0)
    
    combined = list1 + list2
    assert len(combined._items) == 2
    assert len(list1._items) == 1
    assert len(list2._items) == 1