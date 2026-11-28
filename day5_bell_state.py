from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# 2 kübitlik Bell durumu devresi oluşturma
qc = QuantumCircuit(2, 2)
qc.h(0)           # 0. kübite Hadamard (süperpozisyon)
qc.cx(0, 1)       # CNOT (dolanıklık)
qc.measure([0, 1], [0, 1])

# Devre şemasını kaydet
qc.draw('mpl')
plt.savefig('day5_circuit.png', dpi=300, bbox_inches='tight')
plt.close()

# İdeal (gürültüsüz) simülatörde çalıştırma
sim = AerSimulator()
t_qc = transpile(qc, sim)
result = sim.run(t_qc, shots=2048).result()
counts = result.get_counts()
print("İdeal Bell Durumu Sonuçları:", counts)

# Histogramı kaydet
plot_histogram(counts, title="İdeal Simülatör - Bell Durumu Ölçüm Sonuçları")
plt.savefig('day5_hist.png', dpi=300, bbox_inches='tight')
plt.close()