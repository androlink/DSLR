
awk -F "," '{print($1","$2)}' data/dataset_train.csv > ref.csv
LINE_COUNT=$(diff house.csv ref.csv | grep '>' | wc -l)
TOTAL_LINE=$(cat data/dataset_train.csv | wc -l)
echo $(( $TOTAL_LINE - $LINE_COUNT ))
echo $(( $LINE_COUNT ))
echo $(( ($TOTAL_LINE - $LINE_COUNT) * 10000 / $TOTAL_LINE ))