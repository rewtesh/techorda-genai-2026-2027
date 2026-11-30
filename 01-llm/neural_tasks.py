"""Two trained neural-network baselines using NumPy only.

Run: python neural_tasks.py
Outputs actual held-out metrics and learned weights into results/.
No analytic target function is used by prediction methods.
"""
from pathlib import Path
import json
import numpy as np


class MLP:
    def __init__(self, inputs, classification=False, seed=42):
        self.classification = classification
        rng = np.random.default_rng(seed)
        sizes = [inputs, 32, 32, 1]
        self.weights = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]
        self.biases = [np.zeros((1, b)) for b in sizes[1:]]

    def forward(self, x):
        acts = [np.asarray(x, dtype=float)]
        for w, b in zip(self.weights[:-1], self.biases[:-1]):
            acts.append(np.maximum(0, acts[-1] @ w + b))
        y = acts[-1] @ self.weights[-1] + self.biases[-1]
        if self.classification:
            y = 1 / (1 + np.exp(-np.clip(y, -50, 50)))
        acts.append(y)
        return acts

    def predict(self, x):
        return self.forward(x)[-1].ravel()

    def fit(self, x, y, epochs=180, batch_size=256, lr=0.001, seed=7):
        """Mini-batch backpropagation with Adam; test data is never used."""
        y = np.asarray(y).reshape(-1, 1)
        params = self.weights + self.biases
        moment = [np.zeros_like(p) for p in params]
        variance = [np.zeros_like(p) for p in params]
        rng = np.random.default_rng(seed)
        step = 0
        for _ in range(epochs):
            order = rng.permutation(len(x))
            for start in range(0, len(x), batch_size):
                idx = order[start:start + batch_size]
                a = self.forward(x[idx])
                delta = (a[-1] - y[idx]) / len(idx)
                if not self.classification:
                    delta *= 2
                dw, db = [], []
                for layer in range(len(self.weights) - 1, -1, -1):
                    dw.insert(0, a[layer].T @ delta)
                    db.insert(0, delta.sum(axis=0, keepdims=True))
                    if layer:
                        delta = (delta @ self.weights[layer].T) * (a[layer] > 0)
                step += 1
                for i, (p, grad) in enumerate(zip(params, dw + db)):
                    moment[i] = .9 * moment[i] + .1 * grad
                    variance[i] = .999 * variance[i] + .001 * grad * grad
                    p -= lr * (moment[i] / (1 - .9 ** step)) / (np.sqrt(variance[i] / (1 - .999 ** step)) + 1e-8)
        return self

    def save(self, path):
        np.savez(path, **{f'w{i}': w for i, w in enumerate(self.weights)},
                 **{f'b{i}': b for i, b in enumerate(self.biases)},
                 classification=self.classification)


def circle_data(n, seed):
    rng = np.random.default_rng(seed)
    x = rng.uniform(-7, 7, (n, 2))
    # Boundary convention: radius exactly five counts as inside.
    y = (np.sum(x * x, axis=1) <= 25).astype(float)
    return x / 7, y


def max_data(n, seed):
    x = np.random.default_rng(seed).uniform(-1, 1, (n, 3))
    return x, np.max(x, axis=1)


def main():
    output = Path(__file__).parent / 'results'
    output.mkdir(exist_ok=True)
    train_x, train_y = circle_data(12000, 101)
    test_x, test_y = circle_data(4000, 202)
    circle = MLP(2, classification=True).fit(train_x, train_y)
    pred = circle.predict(test_x) >= .5
    theta = np.linspace(0, 2 * np.pi, 360, endpoint=False)
    ring_x = np.concatenate([np.column_stack((r * np.cos(theta), r * np.sin(theta))) for r in (4.9, 5.1)])
    ring_y = np.repeat([1, 0], 360)
    ring_pred = circle.predict(ring_x / 7) >= .5
    circle.save(output / 'circle.npz')
    circle_metrics = {
        'accuracy': float(np.mean(pred == test_y)),
        'false_positives': int(np.sum(pred & (test_y == 0))),
        'false_negatives': int(np.sum(~pred & (test_y == 1))),
        'near_boundary_accuracy_r4_9_and_r5_1': float(np.mean(ring_pred == ring_y)),
    }

    train_x, train_y = max_data(12000, 303)
    test_x, test_y = max_data(4000, 404)
    maximum = MLP(3, seed=43).fit(train_x, train_y)
    predicted = maximum.predict(test_x)
    maximum.save(output / 'maximum.npz')
    edge_x = np.array([[-1, -1, -1], [1, 1, 1], [0, 0, 0], [-.9, -.4, -.7], [1, -1, 0], [.5, .5, -.2]])
    edge_pred = maximum.predict(edge_x)
    metrics = {
        'method': 'NumPy MLP 32/32 ReLU, Adam, 180 epochs; fixed independent train/test seeds',
        'training_samples_per_task': 12000, 'test_samples_per_task': 4000,
        'circle': circle_metrics,
        'maximum': {
            'mae': float(np.mean(np.abs(predicted - test_y))),
            'rmse': float(np.sqrt(np.mean((predicted - test_y) ** 2))),
            'max_absolute_error': float(np.max(np.abs(predicted - test_y))),
            'edge_cases': [{'input': x.tolist(), 'expected': float(np.max(x)), 'prediction': float(p)} for x, p in zip(edge_x, edge_pred)],
        }
    }
    (output / 'metrics.json').write_text(json.dumps(metrics, indent=2), encoding='utf-8')
    print(json.dumps(metrics, indent=2))
    assert metrics['circle']['accuracy'] >= .97, 'Circle validation threshold not reached'
    assert metrics['maximum']['mae'] <= .04, 'Maximum regression threshold not reached'


if __name__ == '__main__':
    main()
