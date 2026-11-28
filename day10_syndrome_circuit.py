import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister

out_dir = os.path.dirname(os.path.abspath(__file__))

data = QuantumRegister(3, 'q')
anc = QuantumRegister(2, 'anc')
syn = ClassicalRegister(2, 's')
qc = QuantumCircuit(data, anc, syn)

# Encoding (Kodlama)
qc.cx(data[0], data[1])
qc.cx(data[0], data[2])
qc.barrier(label='Hata')

# Örnek tekil bit-flip hatası (2. kübitte)
qc.x(data[1])
qc.barrier(label='Sendrom')

# Parite kontrolleri: Z0*Z1 -> anc[0], Z1*Z2 -> anc[1]
qc.cx(data[0], anc[0])
qc.cx(data[1], anc[0])
qc.cx(data[1], anc[1])
qc.cx(data[2], anc[1])

qc.measure(anc, syn)

fig = qc.draw('mpl')
path = os.path.join(out_dir, 'day10_syndrome_circuit.png')
fig.savefig(path, dpi=300, bbox_inches='tight')
plt.close(fig)
print("Kaydedildi:", path)