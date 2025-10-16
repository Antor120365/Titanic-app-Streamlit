import streamlit as st
import pickle
import numpy as np

#----------dataload-----------
model = pickle.load(open("model.pkl","rb"))


#---------page config-------------
st.set_page_config(page_title="Titanic Survived Prediction", page_icon="titanic.png", layout="wide")


#--------Title-------------------
st.title("🚢 Titanic Survived Prediction")
st.markdown("### Enter Passenger Details in the Sidebar")


#------------Sidebar inputs------------------
with st.sidebar:
    st.header("⚙️ Input Features")
    pclass = st.selectbox("pclass", [0,1,2,3])
    sex = st.slider("sex", 0,1, step=1)
    age = st.slider("age", 1.0,100.0, step=.01)
    sibsp = st.select_slider("sibsp", [0,1,2,3,4,5])
    parch = st.text_input("parch", placeholder="Enter parch value 0-6")
    fare = st.slider("fare", 1.0, 100.0, step=.01)
    embarked = st.selectbox("embarked", [0,1,2])
    classs = st.select_slider("class",[0,1,2] )
    who = st.select_slider("who", options=[0,1,2])
    adult_male = st.text_input("adult_male", placeholder="Enter Value 0-2")
    embark_town = st.selectbox("embark_town", [0,1,2])
    alive = st.select_slider("alive",[0,1])
    alone = st.selectbox("alone", [0,1])
    
    submit = st.button("🚢 Predict")

#------------predict---------------
if submit:
    try:
        feature = [[
            pclass, sex,age, sibsp, int(parch) if parch else 0, fare, embarked, classs, who, int(adult_male) if adult_male else 0, embark_town, alive, alone
        ]]
        prediction = model.predict(feature)
        result = "✅ Survived" if prediction[0]==1 else "https://www.istockphoto.com/vector/danger-vector-sign-illustration-isolated-on-white-background-gm1150995124-311786069 Died"
        
#-----------------Result card-------------------
        st.markdown({result})
        
        
    except Exception as e:
        st.error(f"Error : {e}")    
    