import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Generate synthetic data
np.random.seed(42)
narrative_types = ['AI as Tool', 'AI as Threat', 'AI as Partner', 'AI as Assistant']
data = {}
for narrative in narrative_types:
    if narrative == 'AI as Tool':
        data[narrative] = np.random.normal(loc=7, scale=1.5, size=100)
    elif narrative == 'AI as Threat':
        data[narrative] = np.random.normal(loc=3, scale=1.0, size=100)
    elif narrative == 'AI as Partner':
        data[narrative] = np.random.normal(loc=6, scale=1.2, size=100)
    else:
        data[narrative] = np.random.normal(loc=8, scale=0.8, size=100)

df = pd.DataFrame(data)

# Create the box plot
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, palette='viridis')
plt.xlabel('AI Narrative Type', fontsize=12)
plt.ylabel('Human Agency Score', fontsize=12)
plt.title('Distribution of Human Agency Scores across AI Narrative Types', fontsize=14)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
# # Omitted 
plt.savefig('Agency_Distribution.png')