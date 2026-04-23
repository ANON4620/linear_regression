# Linear Regression from Scratch (My First Step into AI)

This project marks my first step into my AI development journey.

---

## What this project does

* Reads real-world data from a CSV file
* Applies a **linear regression model**
* Uses **brute-force (grid search)** to find optimal parameters
* Visualizes:

  * Actual data points
  * Predicted regression line
* Makes predictions based on the trained model

---

## Concepts I learned and implemented

### 1. Linear Regression

* Understanding the relationship between input (study hours) and output (score)
* Model representation:
  [
  y = wx + b
  ]

---

### 2. Cost Function (Mean Squared Error)

* Implemented cost function manually to evaluate model performance:
  [
  J(w, b) = \frac{1}{2m} \sum (prediction - actual)^2
  ]

* Learned how error quantifies model accuracy

---

### 3. Parameter Optimization (Brute Force)

* Used **grid search** to:

  * Try different values of `w` and `b`
  * Find the combination that minimizes cost

* Explored:

  * Effect of step size (precision vs performance)
  * Importance of search space

---

### 4. Data Handling

* Read and processed CSV data using Python
* Converted raw data into usable numerical format
* Maintained correct pairing of features and labels

---

### Visualization

* Used `matplotlib` to:

  * Plot actual data (scatter plot)
  * Plot regression line (line plot)
* Learned why sorting is required for line plots but not for scatter plots

---

### Model Evaluation & Experimentation

* Compared performance with:

  * Different dataset sizes
  * Different parameter values
* Understood that:

  * More data doesn’t always mean better results
  * Model limitations matter

---

## Sample Output

* Scatter plot showing actual data
* Regression line showing predicted relationship
* Optimal values of `w` and `b` printed
* Prediction for a given input

---

## Tech Stack

* Python
* CSV module
* Matplotlib

---

## Next Steps

* Implement **Gradient Descent** for efficient optimization
* Handle larger datasets
* Explore non-linear models
* Move towards building real AI applications

---

## 💬 Final Note

This project is not about perfection — it’s about **learning the fundamentals deeply**.

> This is just the beginning of my journey into AI
