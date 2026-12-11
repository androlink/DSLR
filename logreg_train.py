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

    features_raw = df.copy()


    RETAINED_FEATURES = [
        'Arithmancy',
        'Astronomy',
        'Herbology',
        'Defense Against the Dark Arts',
        'Divination',
        'Muggle Studies',
        'Ancient Runes',
        'History of Magic',
        'Transfiguration',
        # 'Potions',
        'Care of Magical Creatures',
        'Charms',
        'Flying',
        # 'Best Hand'
    ]

    X = prepare_dataframe(features_raw)
    X = X[RETAINED_FEATURES]

    x_min, x_max = X.min(), X.max()
    X = scale(X, x_min, x_max)

    print("start")
    W,B,C = train_ova(X, y, batch_size=50, epochs=500)
    print("finish")

    numpy.savez("model.npz", weights=W,
        bias=B,
        classes=numpy.array(C, dtype=str),
        x_min = numpy.asarray(x_min, dtype=numpy.float64),
        x_max = numpy.asarray(x_max, dtype=numpy.float64),
        retained = numpy.array(RETAINED_FEATURES, dtype=str))

except FileNotFoundError as e:
    print("invalid file name: ", e)
    sys.exit(2)
except Exception as e:
    print("an error occured: ", e)
    sys.exit(2)
