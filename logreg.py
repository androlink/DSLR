from src.normalize_features import scale


from src.normalize_features import prepare_dataframe, min_max_scale
import numpy
from src.ova import train_ova, predict
import pandas

df = pandas.read_csv("data/dataset_train.csv")

y = df['Hogwarts House']

X = df.copy()

X = prepare_dataframe(X)
x_min, x_max = X.min(), X.max()
X = scale(X, x_min, x_max)
X = X.to_numpy(dtype=numpy.float64)

W,B,C = train_ova(X, y)

numpy.savez("model.npz", weights=W,
    bias=B,
    classes=numpy.array(C, dtype=str),
    x_min = numpy.asarray(x_min, dtype=numpy.float64),
    x_max = numpy.asarray(x_max, dtype=numpy.float64))

print(W)
print(B)
print(C)

# X = df.filter(pandas.col('Hogwarts House') == 'Ravenclaw')
# X = X.drop(columns=['Index', 'Last Name' ,'First Name', 'Birthday', 'Hogwarts House'])
# X = X.replace('Left', -1).replace('Right', 1)
# X = X.fillna(0)
# X = min_max_scale(X)
# print(X)

# X = X.to_numpy(dtype=numpy.float64)
# r = predict(X, W, B, C)

# print(r)
