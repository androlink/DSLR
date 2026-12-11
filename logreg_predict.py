from sys import exit
import sys
from src.normalize_features import min_max_scale, scale
from src.ova import predict
import numpy
import pandas

try:
    data_set = sys.argv[1]
    df = pandas.read_csv(data_set)

    features_raw = df.copy()

    model_raw = numpy.load("model.npz")

    weights = model_raw["weights"]
    bias = model_raw["bias"]
    classes = model_raw["classes"].tolist()
    x_min, x_max = model_raw["x_min"], model_raw["x_max"]
    RETAINED_FEATURES = model_raw["retained"]

    # X = df.filter(pandas.col('Hogwarts House') == 'Ravenclaw')
    indices = features_raw["Index"]
    X = features_raw[RETAINED_FEATURES]
    X = X.replace('Left', -1).replace('Right', 1)
    X = X.fillna(0)
    X = scale(X, x_min, x_max)

    X = X.to_numpy(dtype=numpy.float64)
    predictions = predict(X, weights, bias, classes)

    model_raw = numpy.column_stack((indices, predictions))
    numpy.savetxt(
        "houses.csv",
        model_raw,
        delimiter=",",
        fmt="%s",
        header="Index,Hogwarts House",
        comments="")

    print("Predictions printed in houses.csv")

except FileNotFoundError as e:
    print("invalid file name: ", e)
    sys.exit(2)
except Exception as e:
    print("an error occured: ", e)
    sys.exit(2)
