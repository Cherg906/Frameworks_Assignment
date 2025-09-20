import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import string
from wordcloud import WordCloud

# Load data
df = pd.read_csv('metadata.csv')

# Basic info
print(df.shape)
print(df.info())
print(df.isnull().sum())

# Convert date column safely
if 'publish_time' in df.columns:  # Check if column exists
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce') # Convert with error handling
    df['year'] = df['publish_time'].dt.year  # Extract year

# Handle missing data
# Drop rows with missing titles and create a fresh copy
cleaned_df = df.dropna(subset=['title']).copy()

# Add abstract word count safely
cleaned_df['abstract_word_count'] = cleaned_df['abstract'].fillna('').apply(lambda x: len(x.split())) # Count words in abstract

# --- Analysis & Visualizations ---

# Publications per year
year_counts = cleaned_df['year'].value_counts().sort_index() # Count papers per year
plt.figure(figsize=(8,5))
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.savefig('publications_by_year.png')

# Top journals
top_journals = cleaned_df['journal'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=top_journals.values, y=top_journals.index)
plt.title('Top Journals')
plt.xlabel('Number of Papers')
plt.ylabel('Journal')
plt.savefig('top_journals.png')

# Frequent words in titles
all_titles = ' '.join(cleaned_df['title'].dropna()).lower() # Combine all titles and convert to lowercase 
translator = str.maketrans('', '', string.punctuation) # Remove punctuation
all_titles = all_titles.translate(translator)
word_counts = Counter(all_titles.split())
top_words = word_counts.most_common(20)

words, counts = zip(*top_words)  # Unzip into two lists for plotting
plt.figure(figsize=(10,6)) 
sns.barplot(x=list(counts), y=list(words))
plt.title('Top Words in Titles')
plt.savefig('top_words.png')


# Generate Word Cloud of titles
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_titles)
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud of Paper Titles")
plt.savefig('wordcloud_titles.png')

# Distribution of paper counts by source_x
source_counts = cleaned_df['source_x'].value_counts().head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=source_counts.values, y=source_counts.index)
plt.title("Top Sources of Papers")
plt.xlabel("Number of Papers")
plt.ylabel("Source")
plt.savefig('top_sources.png')

# Save cleaned data
cleaned_df.to_csv('cleaned_metadata.csv', index=False)

