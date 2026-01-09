import streamlit as st
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd

st.title("ML Classification with Random Forest")
st.write("This app uses a Random Forest Classifier to classify the Iris dataset.")

@st.cache_data # used to cache the data loading function
def load_data():
    data = load_iris()
    df = pd.DataFrame(data.data, columns=data.feature_names)
    df['target'] = data.target
    return df, data.target_names

df, target_names = load_data()

st.subheader("Iris Dataset")
st.write(df.head())
X = df.drop('target', axis=1)
y = df['target']

# split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Sidebar: model parameters
st.sidebar.subheader("Model Parameters")
n_estimators = st.sidebar.slider("n_estimators", min_value=10, max_value=500, value=100, step=10)

@st.cache_resource
def train_model(n_estimators, random_state=42):
    clf = RandomForestClassifier(n_estimators=n_estimators, random_state=random_state)
    clf.fit(X_train, y_train)
    return clf

model = train_model(n_estimators)

# make predictions on test set
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

st.subheader("Model Performance")
st.write(f"Accuracy: {accuracy:.2f}")
st.text("Classification Report:")
st.code(classification_report(y_test, y_pred, target_names=target_names))

# Compute realistic ranges from the dataset
sepal_min, sepal_max = X['sepal length (cm)'].min(), X['sepal length (cm)'].max()
sepal_mean = X['sepal length (cm)'].mean()
sepal_w_min, sepal_w_max = X['sepal width (cm)'].min(), X['sepal width (cm)'].max()
sepal_w_mean = X['sepal width (cm)'].mean()
petal_min, petal_max = X['petal length (cm)'].min(), X['petal length (cm)'].max()
petal_mean = X['petal length (cm)'].mean()
petal_w_min, petal_w_max = X['petal width (cm)'].min(), X['petal width (cm)'].max()
petal_w_mean = X['petal width (cm)'].mean()

st.subheader("Make a Prediction")
col1, col2 = st.columns(2)
with col1:
    sepal_length = st.slider("Sepal Length (cm)", min_value=float(sepal_min), max_value=float(sepal_max), value=float(sepal_mean), step=0.1)
    sepal_width = st.slider("Sepal Width (cm)", min_value=float(sepal_w_min), max_value=float(sepal_w_max), value=float(sepal_w_mean), step=0.1)
with col2:
    petal_length = st.slider("Petal Length (cm)", min_value=float(petal_min), max_value=float(petal_max), value=float(petal_mean), step=0.1)
    petal_width = st.slider("Petal Width (cm)", min_value=float(petal_w_min), max_value=float(petal_w_max), value=float(petal_w_mean), step=0.01)

if st.button("Predict"):
    input_data = [[sepal_length, sepal_width, petal_length, petal_width]]
    try:
        prediction = model.predict(input_data)[0]
        proba = model.predict_proba(input_data)[0]
        st.write(f"The predicted class is: **{target_names[prediction]}**")
        proba_df = pd.DataFrame({'class': target_names, 'probability': proba})
        st.table(proba_df)
    except Exception as e:
        st.error(f"Prediction failed: {e}")

