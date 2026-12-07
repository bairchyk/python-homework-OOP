import pytest

from main import BaseProduct, Category, LawnGrass, LoggingMixin, Product, Smartphone


def test_base_product_abstract() -> None:
    """Проверка невозможности создания абстрактного класса."""

    with pytest.raises(TypeError):
        BaseProduct()  # type: ignore[abstract]


def test_base_product_inheritance() -> None:
    """Проверка цепочки наследования"""
    assert issubclass(Product, BaseProduct)
    assert issubclass(Smartphone, BaseProduct)
    assert issubclass(LawnGrass, BaseProduct)

    assert issubclass(Product, LoggingMixin)
    assert issubclass(Smartphone, LoggingMixin)
    assert issubclass(LawnGrass, LoggingMixin)

    assert Smartphone.__bases__ == (Product,)
    assert LawnGrass.__bases__ == (Product,)


def test_product_repr(capsys: pytest.CaptureFixture[str]) -> None:
    """Проверка repr и миксин Product"""
    product = Product("Телефон", "Описание", 1200.0, 10)

    expected = "Product('Телефон', 'Описание', 1200.0, 10)"

    assert repr(product) == expected
    assert capsys.readouterr().out == expected + "\n"


def test_smartphone_repr(capsys: pytest.CaptureFixture[str]) -> None:
    """Проверка repr и миксин Smartphone"""
    smartphone = Smartphone(
        "Samsung",
        "Описание",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )

    expected = "Smartphone('Samsung', 'Описание', 180000.0, " "5, 95.5, 'S23 Ultra', 256, 'Серый')"

    assert repr(smartphone) == expected
    assert capsys.readouterr().out == expected + "\n"


def test_grass_repr(capsys: pytest.CaptureFixture[str]) -> None:
    """Проверка repr и миксин LawnGrass"""
    grass = LawnGrass(
        "Газонная трава",
        "Описание",
        500.0,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    expected = "LawnGrass('Газонная трава', 'Описание', 500.0, " "20, 'Россия', '7 дней', 'Зеленый')"

    assert repr(grass) == expected
    assert capsys.readouterr().out == expected + "\n"


@pytest.fixture
def smartphone() -> Smartphone:
    return Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5,
        95.5,
        "S23 Ultra",
        256,
        "Серый",
    )


@pytest.fixture
def grass() -> LawnGrass:
    return LawnGrass("Газонная трава", "Элитная трава для газона", 500.0, 20, "Россия", "7 дней", "Зеленый")


def test_smartphone_init(smartphone: Smartphone) -> None:
    assert smartphone.name == "Samsung Galaxy S23 Ultra"
    assert smartphone.description == "256GB, Серый цвет, 200MP камера"
    assert smartphone.price == 180000.0
    assert smartphone.quantity == 5
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23 Ultra"
    assert smartphone.memory == 256
    assert smartphone.color == "Серый"


def test_grass_init(grass: LawnGrass) -> None:
    assert grass.name == "Газонная трава"
    assert grass.description == "Элитная трава для газона"
    assert grass.price == 500.0
    assert grass.quantity == 20
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"


def test_inheritance(
    smartphone: Smartphone,
    grass: LawnGrass,
) -> None:
    """Проверка наследования"""
    assert isinstance(smartphone, Product)
    assert isinstance(grass, Product)

    assert issubclass(Smartphone, Product)
    assert issubclass(LawnGrass, Product)


def test_smartphone_add(smartphone: Smartphone) -> None:
    smartphone2 = Smartphone(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
        98.2,
        "15",
        512,
        "Gray space",
    )
    """Проверка сложения одного типа смартфонов"""
    assert smartphone + smartphone2 == 2580000.0


def test_grass_add(grass: LawnGrass) -> None:
    grass2 = LawnGrass(
        "Газонная трава 2",
        "Выносливая трава",
        450.0,
        15,
        "США",
        "5 дней",
        "Темно-зеленый",
    )
    """Проверка сложения одного типа газона"""
    assert grass + grass2 == 16750.0


def test_invalid_add(
    smartphone: Smartphone,
    grass: LawnGrass,
) -> None:
    with pytest.raises(TypeError):
        smartphone + grass

    with pytest.raises(TypeError):
        grass + smartphone


def test_product_smartphone_add(smartphone: Smartphone) -> None:
    product = Product("Телефон", "Описание", 10000.0, 3)

    with pytest.raises(TypeError):
        product + smartphone

    with pytest.raises(TypeError):
        smartphone + product


def test_add_smartphone(smartphone: Smartphone) -> None:
    category = Category("Смартфоны", "Описание", [])

    category.add_product(smartphone)

    assert Category.product_count == 1
    assert smartphone.name in category.products


def test_add_grass(grass: LawnGrass) -> None:
    category = Category("Газонная трава", "Описание", [])

    category.add_product(grass)

    assert Category.product_count == 1
    assert grass.name in category.products


@pytest.mark.parametrize(
    "invalid_product",
    ["Not a product", 123, None, [], {}, 3.14],
)
def test_invalid_add_product(invalid_product: object) -> None:
    category = Category("Товары", "Описание", [])

    with pytest.raises(TypeError):
        category.add_product(invalid_product)

    assert Category.product_count == 0
    assert category.products == ""


def test_smartphone_str(smartphone: Smartphone) -> None:
    assert str(smartphone) == ("Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.")


def test_grass_str(grass: LawnGrass) -> None:
    assert str(grass) == ("Газонная трава, 500.0 руб. Остаток: 20 шт.")


def test_smartphone_price_setter(smartphone: Smartphone) -> None:
    smartphone.price = 200000.0

    assert smartphone.price == 200000.0


def test_new_product() -> None:
    product = Product.new_product(
        {
            "name": "Телефон",
            "description": "Описание",
            "price": 10000.0,
            "quantity": 5,
        }
    )

    assert product.name == "Телефон"
    assert product.description == "Описание"
    assert product.price == 10000.0
    assert product.quantity == 5


@pytest.fixture
def test_product() -> list[Product]:
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)
    return [product1, product2, product3]


@pytest.fixture(autouse=True)
def reset_counters() -> None:
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def test_category(test_product: list[Product]) -> Category:
    return Category(
        "Смартфоны",
        "Смартфоны для коммуникации и удобства жизни",
        test_product,
    )


def test_init_product1(test_product: list[Product]) -> None:
    assert test_product[0].name == "Samsung Galaxy S23 Ultra"
    assert test_product[0].description == "256GB, Серый цвет, 200MP камера"
    assert test_product[0].price == 180000.0
    assert test_product[0].quantity == 5


def test_init_category(test_category: Category, test_product: list[Product]) -> None:
    assert test_category.name == "Смартфоны"
    assert test_category.description == "Смартфоны для коммуникации и удобства жизни"
    expected = (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n"
    )
    assert test_category.products == expected


def test_product_count(test_category: Category) -> None:
    assert Category.product_count == 3


def test_category_count(test_category: Category) -> None:
    Category("Телевизоры", "Описание телевизоров", [])

    assert Category.category_count == 2


def test_price_getter() -> None:
    product = Product("Телефон", "Смартфон", 5000.0, 5)

    assert product.price == 5000.0


def test_price_setter_positive() -> None:
    product = Product("Телефон", "Смартфон", 5000.0, 5)

    product.price = 7000.0

    assert product.price == 7000.0


def test_price_setter_negative() -> None:
    product = Product("Телефон", "Смартфон", 5000.0, 5)

    product.price = -1000.0

    assert product.price == 5000.0


def test_price_setter_message(capsys: pytest.CaptureFixture[str]) -> None:
    product = Product("Телефон", "Смартфон", 5000.0, 5)

    capsys.readouterr()

    product.price = -1000.0

    captured = capsys.readouterr()
    assert captured.out == "Цена не должна быть нулевая или отрицательная\n"


def test_products_getter() -> None:
    product = Product("Телефон", "Смартфон", 5000.0, 5)
    category = Category("Электроника", "Техника", [product])

    assert category.products == "Телефон, 5000.0 руб. Остаток: 5 шт.\n"


def test_add_product() -> None:
    category = Category("Электроника", "Техника", [])
    product = Product("Телефон", "Смартфон", 5000.0, 5)

    before_count = Category.product_count

    category.add_product(product)

    assert Category.product_count == before_count + 1
    assert category.products == "Телефон, 5000.0 руб. Остаток: 5 шт.\n"


# Тестирование магического метода Product.__str__
def test_product_str(test_product: list[Product]) -> None:
    assert str(test_product[0]) == "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт."
    assert str(test_product[1]) == "Iphone 15, 210000.0 руб. Остаток: 8 шт."
    assert str(test_product[2]) == "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт."


# Тестирование магического метода Category.__str__
def test_category_str(test_category: Category) -> None:
    assert str(test_category) == "Смартфоны, количество продуктов: 27 шт."


# Тестирование пустой категории
def test_category_str_empty() -> None:
    category = Category("Пустая категория", "Описание", [])

    assert str(category) == "Пустая категория, количество продуктов: 0 шт."


# Тестирование магического метода Product.__add__
def test_product_add(test_product: list[Product]) -> None:
    assert test_product[0] + test_product[1] == 2580000.0
    assert test_product[0] + test_product[2] == 1334000.0
    assert test_product[1] + test_product[2] == 2114000.0


# Тестирование сложения товара с нулевым остатком
def test_product_add_zero_quantity() -> None:
    product1 = Product("Телефон", "Смартфон", 10000.0, 1)
    product2 = Product("Ноутбук", "Игровой", 50000.0, 2)

    product1.quantity = 0

    assert product1 + product2 == 100000.0


# Проверка обновления количества товаров в категории
def test_category_str_after_add(test_category: Category) -> None:
    product = Product("Новый телефон", "Описание", 10000.0, 3)

    test_category.add_product(product)

    assert str(test_category) == "Смартфоны, количество продуктов: 30 шт."


def test_product_zero_quantity() -> None:
    """Проверка создания товара с нулевым количеством."""

    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product("Телефон", "Описание", 10000.0, 0)


def test_new_product_zero_quantity() -> None:
    """Проверка создания товара из словаря."""

    with pytest.raises(
        ValueError,
        match="Товар с нулевым количеством не может быть добавлен",
    ):
        Product.new_product(
            {
                "name": "Телефон",
                "description": "Описание",
                "price": 10000.0,
                "quantity": 0,
            }
        )


def test_smartphone_zero_quantity() -> None:
    """Проверка исключения в классе Smartphone."""

    with pytest.raises(ValueError):
        Smartphone(
            "Samsung",
            "Описание",
            180000.0,
            0,
            95.5,
            "S23 Ultra",
            256,
            "Серый",
        )


def test_grass_zero_quantity() -> None:
    """Проверка исключения в классе LawnGrass."""

    with pytest.raises(ValueError):
        LawnGrass(
            "Газонная трава",
            "Описание",
            500.0,
            0,
            "Россия",
            "7 дней",
            "Зеленый",
        )


def test_middle_price(test_category: Category) -> None:
    """Проверка средней цены товаров."""

    assert test_category.middle_price() == pytest.approx(140333.33333333334)


def test_middle_price_empty() -> None:
    """Проверка средней цены пустой категории."""

    category = Category("Пустая категория", "Описание", [])

    assert category.middle_price() == 0.0


def test_middle_price_one_product() -> None:
    """Проверка категории с одним товаром."""

    product = Product("Телефон", "Описание", 10000.0, 5)
    category = Category("Телефоны", "Описание", [product])

    assert category.middle_price() == 10000.0


def test_middle_price_after_add() -> None:
    """Проверка изменения средней цены после добавления."""

    product1 = Product("Телефон", "Описание", 10000.0, 5)
    product2 = Product("Ноутбук", "Описание", 50000.0, 2)

    category = Category("Электроника", "Описание", [product1])

    category.add_product(product2)

    assert category.middle_price() == 30000.0
