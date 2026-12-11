import pandas
from sklearn.metrics import accuracy_score

if __name__ == '__main__':
  try:
    ref = pandas.read_csv('data/dataset_train.csv')['Hogwarts House']
    results = pandas.read_csv('house.csv')['Hogwarts House']
    print(f"Result accuracy score : {accuracy_score(ref.to_numpy(), results.to_numpy()) * 100}%")
  except Exception as e:
    print(f"Error: ({e})")
    print(f"Please run the training programming, then the predict program before running this checker.")
