import numpy as np

class NeuronallesNetz:
    def __init__(self):
        self.netz = None
        self.neuronAnz = None
        self.fehlerwert = None
        self.schichtanz = None
    def runNeuron(wert,neuron):
        x = wert * neuron[0] + neuron[1]
        if x >= neuron[2]:
            return x
        else:
            neuron[3]
    def runNetz(self,werte):
        self.schichtanz = np.size(self.neuronAnz)


        for i in range(self.schichtanz):
            
        return self.schichtanz







if __name__ == "__main__":
    print("Test")
x = NeuronallesNetz()
x.neuronAnz = np.array([1,24,4])
print(x.runNetz(3))