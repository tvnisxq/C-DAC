# ============================================================
# LOGISTIC REGRESSION FROM SCRATCH
# Student Pass/Fail Prediction
#
# We are NOT using sklearn or any prebuilt ML algorithm.
# We are implementing the mathematical formulas ourselves.
# ============================================================

import numpy as np
import pandas as pd

# NumPy:
# Used for mathematical operations, matrices, arrays,
# matrix multiplication, exponentials, logarithms, etc.

# Pandas:
# Used to create and manipulate our student dataset.

# Matplotlib:
# Used to visualize how our model's loss changes during training.


# ============================================================
# STEP 2: CREATE OUR DATASET
# ============================================================

data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 2, 3, 5, 7,
                    1, 4, 6, 8, 3, 7, 2, 5, 8, 9],

    "attendance": [40, 50, 60, 70, 80, 90, 45, 55, 75, 95,
                   35, 65, 85, 95, 50, 90, 40, 80, 95, 98],

    "result": [0, 0, 0, 1, 1, 1, 0, 0, 1, 1,
               0, 0, 1, 1, 0, 1, 0, 1, 1, 1]
}


# Convert our Python dictionary into a Pandas DataFrame.
# Think of a DataFrame as an Excel spreadsheet inside Python.
df = pd.DataFrame(data)


# ============================================================
# STEP 3: SEPARATE INPUT FEATURES AND TARGET
# ============================================================

# X contains the independent variables.
#
# Independent variables are the information we give
# to the model to make predictions.
#
# Here:
# Column 1 = Study hours
# Column 2 = Attendance
X = df[["study_hours", "attendance"]].values.astype(float)


# y contains the dependent variable.
# This is what we want our model to predict.
# 0 = Fail
# 1 = Pass

# Why reshape(-1, 1)?
# Our original y is a one-dimensional array:
# [0, 0, 0, 1, 1, ...]
# We convert it into a column vector:
# [[0],
#  [0],
#  [0],
#  [1],
#  [1]]
# This makes matrix operations easier and ensures
# our predictions and actual labels have matching shapes.
y = df["result"].values.reshape(-1, 1)

print("\nShape of X:", X.shape)
print("Shape of y:", y.shape)

# Expected:
# X = (20, 2)
# 20 students, 2 features per student.
# y = (20, 1)
# 20 actual results, one per student.   



# ============================================================
# STEP 4: FEATURE STANDARDIZATION
# ============================================================

# Problem:
# Study hours might range between 1 and 9.
# Attendance might range between 35 and 98.
# These features have different numerical scales.
# We standardize them so that both features
# have approximately mean 0 and standard deviation 1.
# Mathematical formula:
# X_scaled = (X - mean) / standard_deviation

# Calculate the mean of each feature.
# axis=0 means calculate separately for each column.
# For example:
# Mean study hours
# Mean attendance

# ============================================================
# STEP 4: FEATURE STANDARDIZATION
# ============================================================

# Problem:
# Study hours might range between 1 and 9.
# Attendance might range between 35 and 98.
# These features have different numerical scales.
# We standardize them so that both features
# have approximately mean 0 and standard deviation 1.
# Mathematical formula:
# X_scaled = (X - mean) / standard_deviation


# Calculate the mean of each feature.
# axis=0 means calculate separately for each column.
# For example:
# Mean study hours
# Mean attendance

mean = np.mean(X, axis=0)


# Calculate standard deviation of each feature.
std = np.std(X, axis=0)


# Standardize the input features.
X = (X - mean) / std


# Display standardized features.
print("\nSTANDARDIZED FEATURES:")
print(X)


# IMPORTANT:
# In a real ML project, calculate mean and std
# using training data only.
# Reuse these same values for validation and test data.


# ============================================================
# STEP 5: BUILD OUR LOGISTIC REGRESSION CLASS
# ============================================================

class LogisticRegression:

    # --------------------------------------------------------
    # INITIALIZATION
    # --------------------------------------------------------
    def __init__(self, learning_rate=0.01, epochs=10000):
        # Learning rate controls how big each parameter update is.
        # A smaller learning rate means smaller updates.
        # A larger learning rate means bigger updates.
        self.learning_rate = learning_rate


        # Epoch means one complete training iteration
        # over the entire dataset.
        # Here, we train for 10,000 iterations.
        self.epochs = epochs



        # These are the parameters the model must learn.
        # We initialize them inside fit(), because
        # the number of weights depends on the number of features.
        self.weights = None
        self.bias = 0.0


        # Store the loss after each epoch.
        # We will use this list to plot the learning curve.
        self.loss_history = []


        
# ========================================================
# STEP 6: SIGMOID FUNCTION
# ========================================================
    def sigmoid(self, z):

        # Mathematical formula:
        #                 1
        # sigmoid(z) = ---------
        #              1 + e^(-z)
        # This function converts any real number
        # into a probability between 0 and 1.

        # Clip z to avoid excessively large exponential values.
        # This is a numerical stability precaution.
        z = np.clip(z, -500, 500)


        # np.exp(-z) calculates e raised to the power -z.
        # Example:
        # If z = 0:
        # sigmoid(0) = 1 / (1 + e^0)
        #             = 1 / 2
        #             = 0.5

         
# ========================================================
# STEP 7: FORWARD PROPAGATION
# ========================================================
    def forward_propogation(self, x):

        # First, calculate the linear combination.
        # Mathematical formula:
        # z = XW + b
        # X = Input feature matrix
        # W = Weight matrix
        # b = Bias


        # np.dot() performs matrix multiplication.
        # X has shape (20, 2).
        # weights has shape (2, 1).
        # Result has shape (20, 1).
        # Every student gets one linear score.


        z = np.dot(X, self.weights) + self.bias
        # Pass the linear score through the Sigmoid function.
        # This converts the linear scores into probabilities.
        predictions = self.sigmoid(z) 

        # Return predicted probabilities.
        return predictions
# ========================================================
# STEP 8: BINARY CROSS-ENTROPY LOSS
# ========================================================
