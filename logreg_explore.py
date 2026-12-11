import sys
import numpy

try:
    data = numpy.load("model.npz")

    weights = data["weights"]
    bias = data["bias"]
    classes = data["classes"].tolist()
    x_min, x_max = data["x_min"], data["x_max"]
    retained = data["retained"]

    print("Weights:")
    print(weights)

    print("Bias:")
    print(bias)

    print("Classes:")
    print(classes)

    print("x_min:")
    print(x_min)

    print("x_max:")
    print(x_max)

    print("retained")
    print(retained)

except FileNotFoundError as e:
    print("invalid file name: ", e)
    sys.exit(2)
except Exception as e:
    print("an error occured: ", e)
    sys.exit(2)
