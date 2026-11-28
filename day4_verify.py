import qiskit
import qiskit_aer
from qiskit_aer import AerSimulator

print("Qiskit Sürümü     :", qiskit.__version__)
print("Qiskit Aer Sürümü :", qiskit_aer.__version__)
print("Aktif Simülatör   :", AerSimulator().name)
print("Kurulum başarıyla doğrulandı.")