from src.normalize_features import min_max_scale, scale
from src.ova import predict
import numpy
import pandas

df = pandas.read_csv("data/dataset_train.csv")


X = df.copy()

data = numpy.load("model.npz")

weights = data["weights"]
bias = data["bias"]
classes = data["classes"].tolist()
x_min, x_max = data["x_min"], data["x_max"]

print("Weights:")
print(weights)

print("Bias:")
print(bias)

print("Classes:")
print(classes)


X = df.filter(pandas.col('Hogwarts House') == 'Ravenclaw')
X = X.drop(columns=['Index', 'Last Name' ,'First Name', 'Birthday', 'Hogwarts House'])
X = X.replace('Left', -1).replace('Right', 1)
X = X.fillna(0)
X = scale(X, x_min, x_max)

X = X.to_numpy(dtype=numpy.float64)
r = predict(X, weights, bias, classes)

print("Predictions: ")
print(r)
