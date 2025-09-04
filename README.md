
# ShopSite — Django лабораторна

## Вимоги
- Python 3.10+

## Швидкий старт
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install django>=5.0
python manage.py migrate
python manage.py loaddata catalog/fixtures/products.json  # або: python manage.py load_sample
python manage.py runserver
```

## Структура
- 5 в'юшок: home, product_list, product_detail, category_detail, order_create
- Кнопка "Купити" на сторінці товару → форма замовлення → запис у БД
- Моделі: Category, Product (8+ полів), Order
- Адмінка: всі моделі зареєстровані
- Шаблони: `base.html` (extends/blocks), Bootstrap + власний `styles.css`
- Фікстури: 2 категорії + 10 товарів

## GitHub
```bash
git init
git add .
git commit -m "Lab1-2: базовий проект, моделі, в'юшки, шаблони"
git branch -M main
git remote add origin https://github.com/<ваш_нік>/shopsite.git
git push -u origin main
```

## Додатково
Див. `lab1.py` — класи Gpt5Thinking та AdvancedThinking з протектед/приватними методами.
