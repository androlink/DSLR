from pandas import DataFrame

def scale(df: DataFrame, X_min, X_max):
    return (df - X_min) / (X_max - X_min)

def prepare_dataframe(df: DataFrame) -> DataFrame:

    df = df.drop(columns=['Index', 'Last Name' ,'First Name', 'Birthday', 'Hogwarts House'])
    df = df.replace('Left', -1).replace('Right', 1)
    df = df.fillna(0)

    return df
