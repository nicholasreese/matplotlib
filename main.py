# Chandler, Todd. The Ultimate Guide to AI Agents with LlamaIndex: 
# From Data Ingestion to Automation (p. 48). (Function). Kindle Edition. 
import matplotlib.pyplot as plt

# Sample data: categories and their counts
categories = ['Category A', 'Category B', 'Category C']
counts = [45, 30, 25]

# Create a bar chart
plt.figure(figsize=(8, 4))
plt.bar(categories, counts, color='skyblue')
plt.title('Frequency of Categories')
plt.xlabel('Category')
plt.ylabel('Count')
plt.tight_layout()

# Save and show the plot
plt.savefig('visualizations/category_distribution.png')
plt.show()

