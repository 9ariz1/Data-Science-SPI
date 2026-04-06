# Import Essential Libraries

import numpy as np
import pandas as pd
import streamlit as st
import warnings
warnings.filterwarnings('ignore')

df=pd.read_csv("retail_data.csv")                # Load Data Set 
df["Order_Date"]=pd.to_datetime(df["Order_Date"])            # Change the dtype

# create web page 

st.title("Retail Sales Dashboard")
st.subheader("Key Metrices")
col1,col2,col3=st.columns(3)
col1.metric("Total Revenue ",df["Revenue"].sum())
col2.metric("Total Order ",df["Order_ID"].nunique())
col3.metric("Average Order Value",round(df["Revenue"].mean(),2))

#Region Filter
region=st.selectbox("Select Region",df["Region"].unique())
filtered_df=df[df['Region']==region]

st.write("Filtered Data",filtered_df)

# Sales By Catagory Bar

st.subheader("Sale By Category")
st.bar_chart(filtered_df.groupby("Category")["Revenue"].sum())


# Monthly Trend 
st.subheader("Monthly Sales Trend")
df["Month"]=df["Order_Date"].dt.to_period('M').astype(str)

st.line_chart(df.groupby("Month")["Revenue"].sum())