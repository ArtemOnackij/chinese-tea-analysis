import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('chinese-tea-dataset.csv')

category_stats = df.groupby('category').agg(
    avg_oxidation=('oxidation_level', 'mean'),
    tea_count=('id', 'count')
).reset_index()

category_stats['avg_oxidation'] = category_stats['avg_oxidation'].round(2)

filtered_stats = category_stats[category_stats['tea_count'] > 10].sort_values(
    by='avg_oxidation', ascending=False
)

print("--- Отфильтрованные категории (сортa > 10) ---")
print(filtered_stats)


plt.figure(figsize=(10, 6))
plt.bar(filtered_stats['category'], filtered_stats['avg_oxidation'], color='teal')
plt.title('Average Oxidation Level by Tea Category (Count > 10)')
plt.xlabel('Category')
plt.ylabel('Average Oxidation')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('tea_oxidation.png')
print("\n График успешно сохранен в файл 'tea_oxidation.png'!")