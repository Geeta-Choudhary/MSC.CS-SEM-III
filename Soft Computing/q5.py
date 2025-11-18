def train_perceptron(X, y, lr=0.1, epochs=10):
    # add bias input = 1 to each sample
    Xb = [x + [1] for x in X]
    # init weights (len = features + bias) to 0
    w = [0.0] * len(Xb[0])
    for _ in range(epochs):
        for xi, target in zip(Xb, y):
            # net = w·x
            net = sum(wj * xj for wj, xj in zip(w, xi))
            # output = sign(net) (0/1 perceptron)
            out = 1 if net >= 0 else 0
            # update rule: w <- w + lr * (target - out) * x
            err = target - out
            if err:
                w = [wj + lr * err * xj for wj, xj in zip(w, xi)]
    return w

# demo on AND gate
X = [[0,0],[0,1],[1,0],[1,1]]
y = [0,0,0,1]
weights = train_perceptron(X, y, lr=0.2, epochs=10)
print("Learned weights (including bias):", weights)
