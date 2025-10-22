import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="Titanic App by Yifei Li", layout="wide")
st.title("Titanic App by Yifei Li")

st.markdown("""
This Streamlit app performs a quick **Exploratory Data Analysis (EDA)** on the Titanic dataset.  
You can view the dataset, explore passenger details, and visualize fare distributions by passenger class.
""")

@st.cache_data
def load_data():
    df = sns.load_dataset("titanic")
    return df

df = load_data()

st.subheader("Titanic Passenger Data Preview")
st.dataframe(df.head(10))


# 📈 箱线图可视化
# ===============================
st.subheader("Fare Distribution by Passenger Class")

fig, ax = plt.subplots(1, 3, figsize=(15, 5))
classes = [1, 2, 3]

for i, pclass in enumerate(classes):
    subset = df[df['pclass'] == pclass]  # ✅ 列名改为小写
    ax[i].boxplot(
        subset['fare'],
        patch_artist=False,
        boxprops=dict(color='#1E5B97'),
        capprops=dict(color='#1E5B97'),
        whiskerprops=dict(color='#1E5B97'),
        flierprops=dict(marker='o', color='#1E5B97', alpha=0.5),
        medianprops=dict(color='#FF5733')
    )
    ax[i].set_title(f'Pclass = {pclass}')
    ax[i].set_xlabel('Passenger Class')
    ax[i].set_ylabel('Fare ($)')

plt.tight_layout()
st.pyplot(fig)


# ===============================
# 📎 页脚
# ===============================
st.markdown("---")
st.markdown("""
**Author:** Yifei Li  
**Dataset:** Titanic (from Seaborn)  
**Framework:** Streamlit + Seaborn + Matplotlib  
""")
