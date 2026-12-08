from sys import exit
import sys
from src.normalize_features import min_max_scale, scale
from src.ova import predict
import numpy
import pandas

try:
    data_set = sys.argv[1]
    df = pandas.read_csv(data_set)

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


    # X = df.filter(pandas.col('Hogwarts House') == 'Ravenclaw')
    indices = X["Index"]
    X = X.drop(columns=['Index', 'Last Name' ,'First Name', 'Birthday', 'Hogwarts House'])
    X = X.replace('Left', -1).replace('Right', 1)
    X = X.fillna(0)
    X = scale(X, x_min, x_max)

    X = X.to_numpy(dtype=numpy.float64)
    predictions = predict(X, weights, bias, classes)

    print("Predictions: ")
    data = numpy.column_stack((indices, predictions))
    numpy.savetxt(
        "house.csv",
        data,
        delimiter=",",
        fmt="%s",
        header="Index,House",
        comments="")

    for index, result in zip(indices, predictions):
        print(f"{index},{result}")


except FileNotFoundError as e:
    print("invalid file name: ", e)
    sys.exit(2)
except Exception as e:
    print("an error occured: ", e)
    sys.exit(2)
