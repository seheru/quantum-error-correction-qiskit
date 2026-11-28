from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

def build_shor_circuit():
    qc = QuantumCircuit(9, 1)
    qc.x(0)  # Mantıksal |1> durumunu hazırla

    # 1. Aşama: Phase-Flip Kodlama
    qc.cx(0, 3)
    qc.cx(0, 6)
    qc.h([0, 3, 6])

    # 2. Aşama: Bit-Flip Kodlama
    qc.cx(0, 1); qc.cx(0, 2)
    qc.cx(3, 4); qc.cx(3, 5)
    qc.cx(6, 7); qc.cx(6, 8)
    qc.barrier()

    # Gürültü Kanalı (Tüm 9 kübite X, Y, Z hatası içeren depolarizasyon)
    qc.id(range(9))
    qc.barrier()

    # 3. Aşama: Bit-Flip Çözümleme ve Düzeltme
    qc.cx(0, 1); qc.cx(0, 2); qc.ccx(1, 2, 0)
    qc.cx(3, 4); qc.cx(3, 5); qc.ccx(4, 5, 3)
    qc.cx(6, 7); qc.cx(6, 8); qc.ccx(7, 8, 6)

    # 4. Aşama: Phase-Flip Çözümleme ve Düzeltme
    qc.h([0, 3, 6])
    qc.cx(0, 3); qc.cx(0, 6); qc.ccx(3, 6, 0)

    qc.measure(0, 0)
    return qc

qc_shor = build_shor_circuit()
qc_shor.draw('mpl', fold=-1)
plt.savefig('day13_shor_circuit.png', dpi=300, bbox_inches='tight')
plt.close()

# p = 0.01, 0.05, 0.10 için depolarizasyon gürültüsü testleri
counts_list = []
p_tests = [0.01, 0.05, 0.10]
for p in p_tests:
    noise_model = NoiseModel()
    noise_model.add_all_qubit_quantum_error(depolarizing_error(p, 1), ['id'])
    sim = AerSimulator(noise_model=noise_model)
    counts = sim.run(transpile(qc_shor, sim, optimization_level=0), shots=2048).result().get_counts()
    counts_list.append(counts)
    print(f"Shor Kodu (p={p}): {counts}")

plot_histogram(
    counts_list,
    legend=[f'p = {p}' for p in p_tests],
    title="9-Kübitlik Shor Kodu - Depolarizasyon Gürültüsü Ölçüm Sonuçları (Hedef: |1>)"
)
plt.savefig('day13_shor_hist.png', dpi=300, bbox_inches='tight')
plt.close()