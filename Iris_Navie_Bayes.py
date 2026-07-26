import pandas as pd

from sklearn.datasets import load_iris
from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

iris=load_iris()
data=pd.DataFrame(iris.data,columns=iris.feature_names)
data['species']=iris.target
print(data.head(5))
print(data.shape)
X=data.drop("species",axis=1)
y=data['species']
X_train,X_test,y_train,y_test=train_test_split(X,y,train_size=0.2,random_state=42)

model=GaussianNB()
model.fit(X_train,y_train)

y_pred=model.predict(X_test)

accuracy=accuracy_score(y_test,y_pred)
print("Accuracy: ",accuracy)

new_flower=pd.DataFrame([[5.1,3.5,1.4,0.2]],columns=X.columns)

prediction=model.predict(new_flower)

print("Prediction flower : ",iris.target_names[prediction[0]])