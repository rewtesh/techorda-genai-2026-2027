# Module 1: Python neural-network tasks

Two implementations are provided: `neural_tasks.py` is a standalone NumPy experiment; `autocode_circle.py` and `autocode_maximum.py` are dependency-free adaptations of the required `NeuronNetwork` interface, submitted as `com/techorda/neuro/demo/service/neuron_network.py` in the respective Autocode branches. Both train during construction and support additional training with `train()`.

The maximum task was completed with 82/100 on 30 November 2026 (automatic tests 30/30, AI review 52/70), commit `1860325c` in branch `three-positive-or-negative-numbers`. The circle task was completed with 79/100 (automatic tests 30/30, AI review 49/70), branch `main`, commit `a38398bd`. Finish task was confirmed for both. The submitted versions use SGD and MSE, unlike the standalone Adam/BCE experiment described below.

The Autocode maximum implementation measured held-out MAE 0.02021 (worst absolute error 0.11579 on 1,000 examples). The circle implementation measured 99.1% classification accuracy on 1,000 held-out points. It returns a continuous probability from `predict` to match the starter tests, and a binary result from `classify`. The additional-training checks passed for both. These are different networks from the NumPy experiment; do not mix their metrics.

## Run

Requires Python 3 and NumPy. From this directory:

```sh
python neural_tasks.py
```

The script trains two separate multilayer perceptrons, saves weights and writes `results/metrics.json` containing measured results. Seeded training and test generators are separate; test labels are used only after training. The implementation uses ReLU hidden layers, sigmoid plus binary cross-entropy gradient for circle classification, a linear output plus mean-squared-error gradient for maximum regression, and Adam updates.

## Task 1: Point inside a circle

Input coordinates are normalized by seven. Training points are uniform over [-7,7] squared, with labels from the radius-five geometric rule. At inference the neural network returns a probability; a threshold of 0.5 produces 0 or 1. The boundary convention is inclusive (distance <= 5); the assignment does not explicitly resolve equality. Separate rings at radius 4.9 and 5.1 check behavior close to the boundary.

## Task 2: Maximum of three numbers

Training triples are uniform over [-1,1] cubed. The network predicts a continuous value. The exact maximum is used only to create labels and calculate errors; prediction does not call `max`. Negative-only triples, ties, endpoints and zero are included in a separate diagnostic table. A learned approximation may be slightly outside the input range, and is not guaranteed to reproduce an exact arithmetic maximum.

## Limitations

The metrics in `results/metrics.json` are local held-out measurements for the standalone NumPy networks, not Autocode scores. Uniform synthetic examples do not establish behavior outside the declared domain. Training is CPU based. The Autocode classifier is trained on [-7,7] squared and cannot guarantee correct behavior for arbitrary distant points or exactly on the circle boundary.
