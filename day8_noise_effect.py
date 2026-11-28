from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, ReadoutError
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Bell devresi
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# 1) İdeal simülasyon
sim_ideal = AerSimulator()
counts_ideal = sim_ideal.run(transpile(qc, sim_ideal), shots=2048).result().get_counts()

# 2) Gürültü modeli tanımlama (Kapı depolarizasyonu + Ölçüm hatası)
noise_model = NoiseModel()
noise_model.add_all_qubit_quantum_error(depolarizing_error(0.03, 1), ['h'])
noise_model.add_all_qubit_quantum_error(depolarizing_error(0.08, 2), ['cx'])
readout_err = ReadoutError([[0.95, 0.05], [0.05, 0.95]])
noise_model.add_all_qubit_readout_error(readout_err)

sim_noisy = AerSimulator(noise_model=noise_model)
counts_noisy = sim_noisy.run(transpile(qc, sim_noisy), shots=2048).result().get_counts()

print("İdeal    :", counts_ideal)
print("Gürültülü:", counts_noisy)

# Karşılaştırma grafiğini kaydet
plot_histogram(
    [counts_ideal, counts_noisy],
    legend=['İdeal Simülasyon', 'Gürültülü Simülasyon'],
    title="Bell Durumu: İdeal vs. Gürültülü Simülasyon Karşılaştırması"
)
plt.savefig('day8_noise_comparison.png', dpi=300, bbox_inches='tight')
plt.close()