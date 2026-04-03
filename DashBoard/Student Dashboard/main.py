# Import Essential Libraries

import numpy as np
import pandas as pd
import streamlit as st
import warnings
warnings.filterwarnings('ignore')

df=pd.read_csv("student_performance.csv")                # Load Data Set 

# create web page
st.title("Student Performance Analysis")                # Title of Web Page
#st.write("This web application allows you to analyze student performance based on various factors such as study time, health, and family support. You can explore the data and visualize the relationships between different variables.")
st.subheader("Data Overview")                        # Subheader for Data Overview

col1,col2,col3,col4,col5=st.columns(5)                                 # Create 3 columns for displaying data overview
col1.metric("Total Students",df.shape[0])                    # Display total number of students
col2.metric("Top Performer Student",(df['Final_Score']>=90).sum())       # Display number of top performers
col3.metric("Average Final Score",round(df['Final_Score'].mean(),2))       # Display average final score
col4.metric("Fail Rate : ",round((df["Final_Score"]<33).mean()*100, 2))
col5.metric("Pass Rate : ",round((df["Final_Score"]>=33).mean()*100, 2)) 


# select box for selecting the variable to analyze
st.subheader("Select Variable to Analyze")                        # Subheader for Variable Selection
option=st.selectbox("Select Variable",("Study_Hours","Gender","Internet_Access"))        # Create a select box for variable selection
# Display the selected variable
st.write("You selected:", option)