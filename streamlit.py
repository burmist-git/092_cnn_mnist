import pandas as pd
import numpy as np

import time
import matplotlib.pyplot as plt
import seaborn as sn

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Conv2D, MaxPooling2D, Flatten
from tensorflow.keras import regularizers

from tensorflow.keras.models import load_model

import streamlit as st
import pandas as pd
import numpy as np

from PIL import Image
import tempfile

from scipy.special import softmax

def frontend():
    st.write("mnist")

    uploaded_model = st.file_uploader("Upload model (.h5)", type=["h5"])
    uploaded_image = st.file_uploader("Upload image", type=["png", "jpg"])

    if uploaded_model is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".h5") as tmp:
            tmp.write(uploaded_model.read())
            model_path = tmp.name

        model = load_model(model_path)
        model.summary()
        st.success("Model loaded!")
        st.write("input_shape   :", model.input_shape)
        
        
    if uploaded_image is not None:
        img = Image.open(uploaded_image).convert("L")
        st.image(img)

        if(model.input_shape == (None, 28, 28, 1)) :
            arr = np.array(img.resize((28, 28), Image.NEAREST)).reshape(1,28,28,1)
        else :
            arr = np.array(img.resize((28, 28), Image.NEAREST)).reshape(1,28*28)
            
        pred = np.squeeze(model.predict(arr))
        softm = softmax(pred)
        #
        df = pd.DataFrame({
            "predifrion": pred,
            "softmaximum": softm
        })
        df = df.sort_values(by="predifrion", ascending=False)
        #
        st.write("uploaded_image : ",uploaded_image.name)
        st.write("uploaded_model : ",uploaded_model.name)
        #print(pred)
        #indices = np.argsort(pred)
        #print(indices)
        #print(indices[-1])
        #st.write("Prediction   :", indices[::-1])
        st.write("Prediction   :", df)
        #st.write("Softmax val. :", softmax(pred[indices]))
        #st.write("Prediction:", indices)

def main():
    frontend()
    
    
if __name__ == "__main__":
    main()


