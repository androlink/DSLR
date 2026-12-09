import pandas
from src.features_enum import Features
from src.visualizer import Visuliazer

if __name__ == '__main__':
  try:
    df = pandas.read_csv("data/dataset_train.csv")
  except Exception as e:
    print(f"Error: ({e})")
    exit(1)

  visualizer = Visuliazer(df)
  for i, feature in enumerate(Features):
    if feature == Features.hogwartsHouse: 
      continue
    visualizer.addScatterPlot(index=i, x='Index', y=feature, yLabel="Grade", title=feature)
  visualizer.show()    
  