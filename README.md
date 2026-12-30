# Iris Flower Classification

This project uses a machine learning model to classify iris flowers into
three species:

-   **Setosa**
-   **Versicolor**
-   **Virginica**

## Dataset

The dataset was provided in an Excel file and contains four input
features:

-   Sepal length
-   Sepal width
-   Petal length
-   Petal width

The data was divided into:

-   **Training set:** 121 samples
-   **Test set:** 30 samples

## Model

A **Linear Regression** model was used for the classification task.

## Results

The model achieved an accuracy of **93%** on the test set.

  Class                    Precision     Recall   F1-score   Support
  ---------------------- ----------- ---------- ---------- ---------
  Setosa                        1.00       1.00       1.00         8
  Versicolor                    0.92       0.92       0.92        12
  Virginica                     0.90       0.90       0.90        10
  **Accuracy**                                    **0.93**    **30**
  **Macro average**         **0.94**   **0.94**   **0.94**    **30**
  **Weighted average**      **0.93**   **0.93**   **0.93**    **30**

## Confusion Matrix

The confusion matrix shows the model's predictions compared with the
actual labels.

![Confusion Matrix](a.png)

## Conclusion

The model correctly classified most of the flowers in the test set. It
classified all Setosa samples correctly and made a small number of
errors between Versicolor and Virginica.

## How to Use

1.  Clone or download this repository.
2.  Make sure the image file `a.png` is in the same folder as this
    README.
3.  Open and run the project code in your Python environment.
