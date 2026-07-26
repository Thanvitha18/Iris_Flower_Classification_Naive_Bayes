# Iris Flower Classificaton Using Naive Bayes

## Project Overview

This project uses the **GaussianNB** to predict the species of an iris flower based on its sepal and petal measurements. The model is trained using the Iris dataset from Scikit-learn 

---

## 📂 Dataset

This project uses the **Iris Dataset** available in Scikit-learn.

### Features

* Sepal Length (cm)
* Sepal Width (cm)
* Petal Length (cm)
* Petal Width (cm)

### Target Classes

* Setosa
* Versicolor
* Virginica

---

## 🛠️ Technologies Used

* Python
* Pandas
* Matplotlib
* Scikit-learn

---

## 🚀 Machine Learning Workflow

1. Import the required libraries
2. Load the Iris dataset
3. Convert the dataset into a Pandas DataFrame
4. Prepare features and target
5. Split the dataset into training and testing sets
6. Train the Random Forest Classifier
7. Make predictions
8. Evaluate the model using Accuracy Score
9. Predict the species of a new flower
10. Display feature importance

---

## 🌲 Algorithm Used

**Naive Bayes**

Naive Bayes is an supervised learning alogrthim mainy used for classfication. It Predicts using proability.Assumes all features are independent . It is based on Bayes theorem.
---

## 📈 Model Performance

* **Algorithm:** Naive Bayes
* **Accuracy:** **95% (0.95)**

> *Note: Model accuracy may vary slightly depending on the train-test split and model parameters.*


---

## 📷 Output

The project displays:

* Model accuracy
* Predicted flower species
* Model evaluation results


---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/Thanvitha18/Iris_Flower_Classification_Naive-Bayes.git
```

### 2. Install the required packages

```bash
pip install -r requirements.txt
```

### 3. Run the project

```bash
python Iris_Naive_Bayes.py
```

---

## 📁 Project Structure

```text
Iris_Flower_Classification_Naive_Bayes/
│── iris_Naive_Bayes.py
│── requirements.txt
|── output.txt
|── README.md
```

---

## 🎯 Learning Outcomes

Through this project, I learned:

* Naive Bayes
* Bayes Theorem
* Train-Test Split
* Model Training
* Predictions
* Accuracy Evaluation
* Machine Learning Workflow using Scikit-learn

---

## 📚 Future Improvements

* Apply feature scaling and compare the model's performance.
* Evaluate the model using a confusion matrix and classification report.
* Test different types of Naive Bayes algorithms (Gaussian, Multinomial, and Bernoulli).
* Perform hyperparameter tuning to improve model performance.
* Compare Naive Bayes with other classification algorithms such as KNN, Decision Tree, Random Forest, and SVM.
* Build a simple web application using Flask or Streamlit for real-time predictions

---

⭐ If you found this project helpful, feel free to star the repository!
