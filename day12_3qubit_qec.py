import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, pauli_error

out_dir = os.path.dirname(os.path.abspath(__file__))

def build_3qubit_bitflip_circuit():
    qc = QuantumCircuit(3, 1)
    qc.x(0)
    qc.cx(0, 1)
    qc.cx(0, 2)
    qc.barrier()
    qc.id([0, 1, 2])
    qc.barrier()
    qc.cx(0, 1)
    qc.cx(0, 2)
    qc.ccx(1, 2, 0)
    qc.measure(0, 0)
    return qc

def build_unencoded_circuit():
    qc = QuantumCircuit(1, 1)
    qc.x(0)
    qc.id(0)
    qc.measure(0, 0)
    return qc

qc_3q = build_3qubit_bitflip_circuit()
qc_1q = build_unencoded_circuit()

# Devre şemasını kaydet
fig_c = qc_3q.draw('mpl')
path_c = os.path.join(out_dir, 'day12_3qubit_circuit.png')
fig_c.savefig(path_c, dpi=300, bbox_inches='tight')
plt.close(fig_c)

p_values = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]
shots = 2048
acc_1q, acc_3q = [], []

for p in p_values:
    noise_model = NoiseModel()
    bit_flip = pauli_error([('X', p), ('I', 1 - p)])
    noise_model.add_all_qubit_quantum_error(bit_flip, ['id'])
    sim = AerSimulator(noise_model=noise_model)

    res_1q = sim.run(transpile(qc_1q, sim, optimization_level=0), shots=shots).result().get_counts()
    res_3q = sim.run(transpile(qc_3q, sim, optimization_level=0), shots=shots).result().get_counts()

    acc_1q.append(res_1q.get('1', 0) / shots)
    acc_3q.append(res_3q.get('1', 0) / shots)

# Başarım grafiğini kaydet
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.plot(p_values, acc_1q, 'o--', label='Düzeltmesiz (1 Kübit)', color='tab:red')
ax.plot(p_values, acc_3q, 's-', label='3-Kübit Bit-Flip Kodu', color='tab:blue')
ax.set_xlabel('Tekil Bit-Flip Hata Olasılığı (p)')
ax.set_ylabel('Doğru Ölçüm Oranı (Başarı)')
ax.set_title('3-Kübitlik Bit-Flip Kodunun Gürültülü Simülasyon Başarımı')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

path_p = os.path.join(out_dir, 'day12_3qubit_perf.png')
fig.savefig(path_p, dpi=300, bbox_inches='tight')
plt.close(fig)

print("Kaydedildi:", path_c)
print("Kaydedildi:", path_p)