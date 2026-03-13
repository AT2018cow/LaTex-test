import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Generate synthetic correlation data
np.random.seed(42)
features = ['Sentiment', 'Complexity', 'Technical Jargon', 'Emotional Tone', 'Human Agency']
corr_matrix = np.random.uniform(low=-0.8, high=0.8, size=(len(features), len(features)))
# Ensure the diagonal is 1
for i in range(len(features)):
    corr_matrix[i, i] = 1.0

# Create a Pandas DataFrame from the correlation matrix
df = pd.DataFrame(corr_matrix, columns=features, index=features)

# Create the heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(df, annot=True, cmap='coolwarm', fmt='.2f', linewidths=.5)
plt.title('Correlation Matrix of AI Narrative Features and Human Agency Perception', fontsize=14)
plt.tight_layout()
# # Omitted 
plt.savefig('Correlation_Matrix.png')