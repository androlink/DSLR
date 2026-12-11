import pandas
from sklearn.metrics import accuracy_score

if __name__ == '__main__':
  ref = pandas.read_csv('data/dataset_train.csv')['Hogwarts House']
  results = pandas.read_csv('houses.csv')['Hogwarts House']
  print(f"Result accuracy score : {accuracy_score(ref.to_numpy(), results.to_numpy()) * 100}%")
