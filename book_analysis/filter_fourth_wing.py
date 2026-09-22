import pandas as pd

print("Завантаження основного датасету...")
# Замініть 'full_cleaned_dataset.csv' на ту назву, яку вам скине колега
df = pd.read_csv('full_cleaned_dataset.csv')

print(f"Початкова кількість рядків: {len(df)}")

# Припускаємо, що колонка з текстом називається 'body' (це стандарт для архівів Reddit),
# а колонка з сабреддітом - 'subreddit'.
# Якщо колега назве їх інакше - просто змініть ці назви тут.

# Умова 1: Коментар належить до сабреддіту FourthWing (регістронезалежно)
condition_subreddit = df['subreddit'].str.lower() == 'fourthwing'

# Умова 2: Текст коментаря містить ключову фразу "fourth wing" (na=False ігнорує порожні рядки)
condition_keyword = df['body'].str.lower().str.contains('fourth wing', na=False)

# Фільтруємо датасет: нам підходить АБО перша, АБО друга умова (оператор | означає "АБО")
print("Фільтрація піддатасету...")
subdataset = df[condition_subreddit | condition_keyword]

# Видаляємо дублікати на всякий випадок (якщо вони залишилися після колеги)
subdataset = subdataset.drop_duplicates()

print(f"Знайдено коментарів про Fourth Wing: {len(subdataset)}")

# Зберігаємо готовий піддатасет
subdataset.to_csv('fourth_wing_comments.csv', index=False)
print("Піддатасет успішно збережено у файл 'fourth_wing_comments.csv'!")