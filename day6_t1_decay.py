import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, thermal_relaxation_error

out_dir = os.path.dirname(os.path.abspath(__file__))

t1 = 50.0   # 50 mikrosaniye
t2 = 70.0   # 70 mikrosaniye
times = np.linspace(0, 150, 16)
shots = 2048
probs_1 = []

qc = QuantumCircuit(1, 1)
qc.x(0)      # |1> durumunu hazırla
qc.id(0)     # Bekleme süresi boyunca T1/T2 gürültüsü uygulanacak
qc.measure(0, 0)

for t in times:
    nm = NoiseModel()
    err = thermal_relaxation_error(t1, t2, t)
    nm.add_all_qubit_quantum_error(err, ['id'])
    sim = AerSimulator(noise_model=nm)
    counts = sim.run(transpile(qc, sim, optimization_level=0), shots=shots).result().get_counts()
    probs_1.append(counts.get('1', 0) / shots)

fig, ax = plt.subplots(figsize=(6, 4.5))
ax.plot(times, probs_1, 'o', label='Qiskit Aer Simülasyonu', color='tab:blue')
ax.plot(times, np.exp(-times / t1), '--', label=r'Teorik $e^{-t/T_1}$ ($T_1=50\mu s$)', color='tab:red')
ax.set_xlabel(r'Bekleme Süresi $t$ ($\mu s$)')
ax.set_ylabel(r'$|1\rangle$ Durumunda Kalma Olasılığı')
ax.set_title(r'$T_1$ Termal Gevşeme (Amplitude Damping) Simülasyonu')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

path = os.path.join(out_dir, 'day6_t1_decay.png')
fig.savefig(path, dpi=300, bbox_inches='tight')
plt.close(fig)
print("Kaydedildi:", path)