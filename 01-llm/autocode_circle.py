"""Learned circle classifier; predict returns probability, classify returns 0 or 1."""
import math
import random


class DenseLayer:
    def __init__(self, inputs, outputs, rng, relu=True):
        self.relu = relu
        self.weights = [[rng.gauss(0, math.sqrt(2 / inputs)) for _ in range(inputs)] for _ in range(outputs)]
        self.biases = [0.0] * outputs

    def activate(self, inputs):
        values = [sum(w*x for w,x in zip(row, inputs))+b for row,b in zip(self.weights,self.biases)]
        return [max(0.0,v) for v in values] if self.relu else [1/(1+math.exp(-max(-50,min(50,v)))) for v in values]


class NeuronNetwork:
    def __init__(self):
        self.rng = random.Random(2026)
        self.layers = [DenseLayer(2,16,self.rng), DenseLayer(16,16,self.rng), DenseLayer(16,1,self.rng,False)]
        self.training_inputs, self.training_outputs = self.generate_data(1200, 37)
        self.test_inputs, self.test_outputs = self.generate_data(1000, 91)
        self.train(epochs=90, learning_rate=0.03)

    @staticmethod
    def generate_data(count, seed):
        rng = random.Random(seed)
        xs = [[rng.uniform(-7,7) for _ in range(2)] for _ in range(count)]
        return xs, [[float(x*x+y*y <= 25)] for x,y in xs]

    def initialize_weights(self, layer):
        for row in layer.weights:
            row[:] = [self.rng.gauss(0,math.sqrt(2/len(row))) for _ in row]
        layer.biases[:] = [0.0]*len(layer.biases)

    def predict(self, inputs):
        if len(inputs)!=2 or not all(math.isfinite(v) for v in inputs):
            raise ValueError('Expected two finite coordinates')
        output = [v/5 for v in inputs]
        for layer in self.layers:
            output = layer.activate(output)
        return output

    def classify(self, inputs):
        return int(self.predict(inputs)[0] >= 0.5)

    def train(self, training_inputs=None, training_outputs=None, epochs=30, learning_rate=0.015):
        xs = self.training_inputs if training_inputs is None else training_inputs
        ys = self.training_outputs if training_outputs is None else training_outputs
        if not xs or len(xs)!=len(ys):
            raise ValueError('Training inputs and targets must have matching nonzero length')
        order = list(range(len(xs)))
        for epoch in range(epochs):
            self.rng.shuffle(order)
            loss = 0.0
            for index in order:
                activations = [[v/5 for v in xs[index]]]
                for layer in self.layers:
                    activations.append(layer.activate(activations[-1]))
                error = activations[-1][0]-ys[index][0]
                loss += error*error
                probability = activations[-1][0]
                delta = [2*error*probability*(1-probability)]
                for li in range(len(self.layers)-1,-1,-1):
                    layer = self.layers[li]
                    previous = activations[li]
                    # Propagate using unchanged weights, then update this layer.
                    upstream = [sum(row[j]*d for row,d in zip(layer.weights,delta)) for j in range(len(previous))] if li else []
                    for i,(row,d) in enumerate(zip(layer.weights,delta)):
                        for j,value in enumerate(previous):
                            row[j] -= learning_rate*d*value
                        layer.biases[i] -= learning_rate*d
                    if li:
                        delta = [d if value>0 else 0.0 for d,value in zip(upstream,previous)]
            if epoch%1000==0 or epoch==epochs-1:
                print('epoch=%d mse=%.8f' % (epoch,loss/len(xs)))


if __name__=='__main__':
    network = NeuronNetwork()
    accuracy = sum(network.classify(x)==y[0] for x,y in zip(network.test_inputs,network.test_outputs))/len(network.test_inputs)
    print('Held-out accuracy:',accuracy)
    before = network.predict([1,1])[0]
    network.train()
    after = network.predict([1,1])[0]
    print('Inside probability before/after:',before,after)
    assert abs(after-1)<abs(before-1)
    assert accuracy>=0.95
