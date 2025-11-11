#importar la libreria
import seaborn as sns
import matplotlib.pyplot as plt
#Crear un dataframe
df = sns.load_dataset('iris')
"""sns.barplot(x='species', y='sepal_length', data=df)
plt.title('Longitud del Sépalo por especie')
plt.show()"""
"""sns.scatterplot(x='sepal_length', y='sepal_width', data=df)
plt.title('Gráfico de relacíon entre longitud y ancho del sépalo')
plt.show()"""


iris = sns.load_dataset('iris')

"""iris_numerico = iris.select_dtypes(include=["float64", "int64"])

correlation_matrix = iris_numerico.corr()

sns.heatmap(correlation_matrix, annot=True, cmap='hot')
plt.title("Correlacipn entre variables ")
plt.show()"""


from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
# Características y etiquetas
X = iris.drop(columns='species')
y = iris['species']
# Dividir en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3)
# Crear y entrenar el modelo k-NN
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train, y_train)
# Predecir
y_pred = knn.predict(X_test)
# Evaluar la precisión
accuracy = accuracy_score(y_test, y_pred)
print(f"Precisión: {accuracy:.2f}")




