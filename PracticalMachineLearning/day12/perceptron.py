class Perceptron:
    def __init__(self, n_inputs, lr=0.1, epochs=10):
        self.weights = [0.0] * n_inputs # initializes all weights with 0
        self.bias = 0.0
        self.lr = lr
        self.epochs = epochs

    '''
    Predicts output for a given input
    '''
    def predict(self, x):
        # Wieghted sum + bias
        z = sum(w * xi for w, xi in zip(self.weights, x)) + self.bias

        # Step activation function
        return 1 if z >= 0 else 0

    # This function trains the Perceptron.
    def fit(self, X, y):
        for _ in range(self.epochs):
            for xi, target in zip(X, y):
                error = target - self.predict(xi)

                # Update weights and bias if prediction was wrong
                if error != 0:
                    # Adjust the weights
                    self.weights = [
                        w + self.lr * error * x_val
                        for w, x_val in zip(self.weights, xi)
                    ]
                    # Adjust the bias
                    self.bias += self.lr * error


# Example: Learning the logical AND gate
X = [[0,0], [0,1], [1,0], [1,1]]
y = [0, 0, 0, 1]

# Creating the model: Here we create an object of the Perceptron class
model = Perceptron(n_inputs=2, lr=0.1, epochs=10)

# Train the model
model.fit(X, y)

print("Learned Weights:", model.weights)
print("Learned bias:", model.bias)

# Print Actual values and predictions side by side
for sample, actual in zip(X, y):
    print(f"{sample} -> Actual: {actual}, Predicted: {model.predict(sample)}")