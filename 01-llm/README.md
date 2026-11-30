# Module 1: Python neural-network tasks

This standalone implementation covers both tasks read on the course platform. It is not yet adapted to an Autocode starter repository: that repository requires separate Git authorization, and its expected function signatures and tests have not yet been inspected.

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

Reported metrics are local held-out measurements, not an Autocode score or mentor grade. Uniform synthetic examples do not establish behavior outside the declared domain. Training is CPU based and may take several minutes. Inspect the code and the saved error measurements before adapting it to a required submission interface.
