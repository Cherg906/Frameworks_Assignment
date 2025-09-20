import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

df = pd.read_csv('cleaned_metadata.csv')

min_year = int(df['year'].min())
max_year = int(df['year'].max())
year_range = st.slider("Select year range", min_year, max_year, (min_year, max_year)) # Default to full range
df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])] # Filter by year range

st.write(df_filtered[['title', 'journal', 'year']].head(10))  # Show first 10 entries

year_counts = df_filtered['year'].value_counts().sort_index() # Count papers per year
fig, ax = plt.subplots() # Create a figure and axis
ax.bar(year_counts.index, year_counts.values) 
ax.set_title('Publications by Year')   
ax.set_xlabel('Year')
ax.set_ylabel('Number of Papers')
st.pyplot(fig)  # Display the plot in Streamlit

top_journals = df_filtered['journal'].value_counts().head(10)    # Top 10 journals
fig2, ax2 = plt.subplots()
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2)  # Create bar plot on the axis
ax2.set_title('Top Journals') 
st.pyplot(fig2)