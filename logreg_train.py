import sys
from src.normalize_features import scale


from src.normalize_features import prepare_dataframe, min_max_scale
import numpy
from src.ova import train_ova
import pandas

try :
    data_set = sys.argv[1]
    df = pandas.read_csv(data_set)

    y = df['Hogwarts House']

    X = df.copy()

    X = prepare_dataframe(X)
    x_min, x_max = X.min(), X.max()
    X = scale(X, x_min, x_max)

    print("start")
    W,B,C = train_ova(X, y, batch_number=50)
    print("finish")

    numpy.savez("model.npz", weights=W,
        bias=B,
        classes=numpy.array(C, dtype=str),
        x_min = numpy.asarray(x_min, dtype=numpy.float64),
        x_max = numpy.asarray(x_max, dtype=numpy.float64))

    print(W)
    print(B)
    print(C)
except FileNotFoundError as e:
    print("invalid file name: ", e)
    sys.exit(2)
except Exception as e:
    print("an error occured: ", e)
    sys.exit(2)
