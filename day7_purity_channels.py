import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, pauli_error, depolarizing_error

out_dir = os.path.dirname(os.path.abspath(__file__))

qc = QuantumCircuit(1)
qc.ry(np.pi / 3, 0)  # Hem X hem Z hatasından etkilenecek genel süperpozisyon durumu
qc.id(0)
qc.save_density_matrix()

p_vals = np.linspace(0, 0.5, 11)
purity_x, purity_z, purity_dep = [], [], []

for p in p_vals:
    channels = [
        (pauli_error([('X', p), ('I', 1 - p)]), purity_x),
        (pauli_error([('Z', p), ('I', 1 - p)]), purity_z),
        (depolarizing_error(p, 1), purity_dep),
    ]
    for err, store in channels:
        nm = NoiseModel()
        nm.add_all_qubit_quantum_error(err, ['id'])
        sim = AerSimulator(method='density_matrix', noise_model=nm)
        rho = sim.run(transpile(qc, sim, optimization_level=0)).result().data()['density_matrix']
        store.append(float(np.real(rho.purity())))

fig, ax = plt.subplots(figsize=(6, 4.5))
ax.plot(p_vals, purity_x, 'o-', label='Bit-Flip Kanalı (X)')
ax.plot(p_vals, purity_z, 's-', label='Phase-Flip Kanalı (Z)')
ax.plot(p_vals, purity_dep, '^-', label='Depolarizasyon Kanalı')
ax.set_xlabel('Hata Olasılığı (p)')
ax.set_ylabel(r'Durum Saflığı $\mathrm{Tr}(\rho^2)$')
ax.set_title('Kuantum Hata Kanallarının Durum Saflığına Etkisi')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

path = os.path.join(out_dir, 'day7_purity_channels.png')
fig.savefig(path, dpi=300, bbox_inches='tight')
plt.close(fig)
print("Kaydedildi:", path)