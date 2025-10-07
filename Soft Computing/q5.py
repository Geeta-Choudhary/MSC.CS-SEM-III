
import numpy as np


X = np.array([[0, 0],
              [0, 1],
              [1, 0],
              [1, 1]])

y = np.array([0, 0, 0, 1])


weights = np.zeros(X.shape[1])
bias = 0
learning_rate = 0.1
epochs = 10


def activation(value):
    return 1 if value >= 0 else 0

#  Training using Perceptron Learning Rule
for epoch in range(epochs):
    print(f"Epoch {epoch+1}")
    for i in range(len(X)):
        # Calculate weighted sum
        linear_output = np.dot(X[i], weights) + bias
        # Apply activation function
        y_pred = activation(linear_output)
        # Update weights and bias
        error = y[i] - y_pred
        weights += learning_rate * error * X[i]
        bias += learning_rate * error
        print(f"Input: {X[i]}, Predicted: {y_pred}, Error: {error}, Weights: {weights}, Bias: {bias}")
    print("-----")

print("Training completed.")
print("Final Weights:", weights)
print("Final Bias:", bias)
