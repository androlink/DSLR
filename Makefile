

all: train explore predict accuracy

train:
	python3 logreg_train.py data/dataset_train.csv

predict:
	python3 logreg_predict.py data/dataset_train.csv
accuracy:
	python3 accuracy_checker.py
explore:
	python3 logreg_explore.py
