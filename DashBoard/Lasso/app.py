import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df=pd.read_csv('sales_data.csv')

# load model 
import pickle
with open("Lasso.pkl","rb") as f:
    model=pickle.load(f)


st.title("Lasso Implementation")
tv=st.number_input("Enter the TV ads : ")
radio=st.number_input("Enter the Radio ads : ")
newspaper=st.number_input("Enter the Newspaper ads : ")

if st.button("Predict Sales"):
    input_data=np.array([[tv,radio,newspaper]])
    prediction=model.predict(input_data)
    st.write(f"Predicted Sales on ads : {prediction[0]:.2f}")

X=df[["TV","Radio","Newspaper"]]
#y=df[["Sales"]]

features=X.columns
coefficient=model.coef_

# show bar chart of features and coefficients
st.subheader("Feature Coefficients")
conf_df=pd.DataFrame({"Feature":features,"Coefficient":coefficient})
st.bar_chart(conf_df.set_index("Feature"))