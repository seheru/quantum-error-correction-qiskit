import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error

out_dir = os.path.dirname(os.path.abspath(__file__))

def qc_unencoded():
    qc = QuantumCircuit(1, 1)
    qc.x(0); qc.id(0); qc.measure(0, 0)
    return qc

def qc_3qubit():
    qc = QuantumCircuit(3, 1)
    qc.x(0); qc.cx(0, 1); qc.cx(0, 2)
    qc.id([0, 1, 2])
    qc.cx(0, 1); qc.cx(0, 2); qc.ccx(1, 2, 0)
    qc.measure(0, 0)
    return qc

def qc_shor():
    qc = QuantumCircuit(9, 1)
    qc.x(0)
    qc.cx(0, 3); qc.cx(0, 6); qc.h([0, 3, 6])
    qc.cx(0, 1); qc.cx(0, 2); qc.cx(3, 4); qc.cx(3, 5); qc.cx(6, 7); qc.cx(6, 8)
    qc.id(range(9))
    qc.cx(0, 1); qc.cx(0, 2); qc.ccx(1, 2, 0)
    qc.cx(3, 4); qc.cx(3, 5); qc.ccx(4, 5, 3)
    qc.cx(6, 7); qc.cx(6, 8); qc.ccx(7, 8, 6)
    qc.h([0, 3, 6]); qc.cx(0, 3); qc.cx(0, 6); qc.ccx(3, 6, 0)
    qc.measure(0, 0)
    return qc

print("Simülasyon başlıyor...", flush=True)
c1, c3, c9 = qc_unencoded(), qc_3qubit(), qc_shor()
p_values = [0.0, 0.02, 0.05, 0.08, 0.10, 0.15, 0.20, 0.25, 0.30]
shots = 1024
res1, res3, res9 = [], [], []

print(f"{'p':<6} | {'Düzeltmesiz':<12} | {'3-Kübit':<10} | {'9-Kübit Shor':<12}", flush=True)
print("-" * 48, flush=True)

for p in p_values:
    nm = NoiseModel()
    nm.add_all_qubit_quantum_error(depolarizing_error(p, 1), ['id'])
    sim = AerSimulator(noise_model=nm)

    r1 = sim.run(transpile(c1, sim, optimization_level=0), shots=shots).result().get_counts().get('1', 0) / shots
    r3 = sim.run(transpile(c3, sim, optimization_level=0), shots=shots).result().get_counts().get('1', 0) / shots
    r9 = sim.run(transpile(c9, sim, optimization_level=0), shots=shots).result().get_counts().get('1', 0) / shots

    res1.append(r1); res3.append(r3); res9.append(r9)
    print(f"{p:<6.2f} | {r1:<12.4f} | {r3:<10.4f} | {r9:<12.4f}", flush=True)

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.plot(p_values, res1, 'o--', label='Düzeltmesiz (1 Kübit)', color='tab:red')
ax.plot(p_values, res3, '^-',  label='3-Kübit Bit-Flip Kodu', color='tab:orange')
ax.plot(p_values, res9, 's-',  label='9-Kübit Shor Kodu', color='tab:green')
ax.set_xlabel('Depolarizasyon Hata Olasılığı (p)')
ax.set_ylabel('Doğru Ölçüm Oranı (Başarı)')
ax.set_title('Depolarizasyon Gürültüsü Altında Hata Düzeltme Performans Karşılaştırması')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend()

path_comp = os.path.join(out_dir, 'day14_comparison.png')
fig.savefig(path_comp, dpi=300, bbox_inches='tight')
plt.close(fig)

print("Kaydedildi:", path_comp, flush=True)