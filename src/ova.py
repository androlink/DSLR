
from pandas import DataFrame
import numpy

from numpy.typing import NDArray


def sigmoïd(z: NDArray[numpy.float64]) -> NDArray[numpy.float64]:
    return 1. / (1. + numpy.exp(-z))

def train_binary(
    df: DataFrame,
    y_binary: NDArray[numpy.float64],
    learning_rate: float=0.1,
    epochs:int=1000,
    batch_size: int = 20
):
    # m: number of train sample (students)
    # n: number of features

    X = df.to_numpy(dtype=numpy.float64)
    n = X.shape[1]
    rng = numpy.random.default_rng(42)

    weights = rng.random(n)
    # weights = numpy.zeros(n)
    bias = 0

    for i in range(epochs):

        for i in range(10):
            indices = numpy.random.choice(X.shape[0], size=batch_size, replace=False)

            x_batch = X[indices]
            y_batch = y_binary[indices]
            m = len(x_batch)

            predictions = probability(x_batch, weights, bias)

            # Gradient descend
            delta_teta = (1/m) * numpy.dot(x_batch.T, predictions - y_batch)
            delta_bias = (1/m) * numpy.sum(predictions - y_batch)

            weights -= learning_rate * delta_teta
            bias -= learning_rate * delta_bias

    return weights, bias

def probability(
    X: NDArray[numpy.float64],
    weights:NDArray[numpy.float64],
    bias: float
) -> NDArray[numpy.float64]:

    # Prediction
    z = numpy.dot(X, weights) + bias
    # Probability
    return sigmoïd(z)

def train_ova(
    X: DataFrame,
    y: NDArray[numpy.int64],
    learning_rate: float = 0.1,
    epochs: int = 1000,
    batch_size: int = 20
) -> tuple[NDArray[numpy.float64], NDArray[numpy.float64], NDArray[numpy.int64]]:


    classes = numpy.unique(y)
    all_weights = []
    all_biases = []
    for c in classes:
        print(f"train {c}")
        y_binary = (y == c).astype(numpy.int64)
        weights, bias = train_binary(X, y_binary, learning_rate, epochs, batch_size)

        all_weights.append(weights)
        all_biases.append(bias)

    return numpy.array(all_weights), numpy.array(all_biases), classes


def predict(
    X:DataFrame,
    weights:NDArray[numpy.float64],
    biases:NDArray[numpy.float64],
    classes:NDArray[numpy.int64],
):
    # X: all students
    # weights: weights of the four models
    # biases: biases of the four models

    probabilities = sigmoïd(
        numpy.dot(X, weights.T) + biases
    )
    predictions = numpy.argmax(probabilities, axis=1)

    return numpy.array(classes)[predictions]
