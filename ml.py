import numpy as np

# -----------------------------
# Step 1: Get Network Parameters
# -----------------------------
I = int(input("Enter number of input neurons (I): "))
J = int(input("Enter number of hidden neurons (J): "))
K = int(input("Enter number of output neurons (K): "))
eta = float(input("Enter learning rate (eta): "))
epochs = int(input("Enter number of epochs: "))

# -----------------------------
# Step 2: XOR Dataset (Bipolar)
# -----------------------------
print("\nUsing bipolar XOR data (-1, 1).")
inputs = np.array([[-1, -1],
                   [-1,  1],
                   [ 1, -1],
                   [ 1,  1]])
targets = np.array([[-1], [1], [1], [-1]])  # Expected outputs

# Validate input/output dimensions
if I != 2 or K != 1:
    print("⚠️ Warning: This XOR dataset is configured for I=2 and K=1.")

# -----------------------------
# Step 3: Initialize Weights
# -----------------------------
# Random weights between -0.5 and 0.5
Wih = np.random.uniform(-0.5, 0.5, (I, J))   # Input → Hidden
bh = np.random.uniform(-0.5, 0.5, (1, J))    # Hidden Bias
Who = np.random.uniform(-0.5, 0.5, (J, K))   # Hidden → Output
bo = np.random.uniform(-0.5, 0.5, (1, K))    # Output Bias

# -----------------------------
# Step 4: Training Loop
# -----------------------------
for epoch in range(epochs):
    # ---- Forward Pass ----
    hidden_input = np.dot(inputs, Wih) + bh
    hidden_output = np.tanh(hidden_input)  # Activation for hidden layer

    final_input = np.dot(hidden_output, Who) + bo
    output = np.tanh(final_input)  # Activation for output layer

    # ---- Error Calculation ----
    error = targets - output
    mse = np.mean(error ** 2)

    # ---- Backward Pass ----
    # Output layer delta
    delta_output = error * (1 - output ** 2)  # derivative of tanh

    # Hidden layer delta
    delta_hidden = (1 - hidden_output ** 2) * np.dot(delta_output, Who.T)

    # ---- Weight Updates ----
    Who += eta * np.dot(hidden_output.T, delta_output)  # Update Who
    bo += eta * np.sum(delta_output, axis=0, keepdims=True)  # Update output bias

    Wih += eta * np.dot(inputs.T, delta_hidden)  # Update Wih
    bh += eta * np.sum(delta_hidden, axis=0, keepdims=True)  # Update hidden bias

    # Print progress
    print(f"Epoch {epoch + 1}/{epochs}: MSE = {mse:.6f}")

# -----------------------------
# Step 5: Final Output
# -----------------------------
print("\nFinal Network Outputs:")
final_hidden = np.tanh(np.dot(inputs, Wih) + bh)
final_output = np.tanh(np.dot(final_hidden, Who) + bo)

for i in range(len(inputs)):
    print(f"Input: {inputs[i]} → Output: {final_output[i][0]:.4f} | Target: {targets[i][0]}")
