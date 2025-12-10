from faker import Faker
from users.models import User
from post.models import Post
from category.models import Category
import random

fake = Faker()


def generate_fake_users(count=50):
    for _ in range(count):
        if fake.boolean(chance_of_getting_true=50):
            identifier = fake.email()
        else:
            identifier = fake.msisdn()

        User.objects.create(
            identifier=identifier,
            is_active=True,
            is_staff=False,
            activation_code = fake.pystr(min_chars=10, max_chars=20)
        )



def generate_fake_posts(count=50):
    users = list(User.objects.all())
    categories = list(Category.objects.all())

    if not users:
        raise ValueError("Нет ни одного пользователя. Сначала сгенерируйте User.")
    if not categories:
        raise ValueError("Нет ни одной категории. Добавьте Category.")

    for _ in range(count):
        Post.objects.create(
            title=fake.sentence(nb_words=4),
            description=fake.paragraph(nb_sentences=5),
            category=random.choice(categories),
            owner=random.choice(users),
            currency="KGS",
            condition=random.choice(["new", "used"]),
            price=round(random.uniform(500, 50000), 2),
            views=random.randint(0, 3000),
            is_active=True,
        )

    return f"{count} фейковых постов успешно создано!"



def generate_fake_categories(names=None):
    if names is None:
        names = [fake.word() for _ in range(10)]

    for name in names:
        Category.objects.get_or_create(name=name)

    print(f"{len(names)} категорий успешно создано!")