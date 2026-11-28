# Kuantum Hata Düzeltme (QEC) ve Gürültülü Devre Simülasyonları

Bu depo, staj çalışması kapsamında **IBM Qiskit** ve **Qiskit Aer** kullanılarak gerçekleştirilen temel kuantum devreleri, gürültü modelleme ve kuantum hata düzeltme (3-Kübit Bit-Flip ve 9-Kübit Shor Kodu) simülasyonlarını içermektedir.

## Dosya Yapısı
- `day4_verify.py` – Qiskit ve Qiskit Aer kurulum doğrulaması
- `day5_bell_state.py` – Bell durumu devresi ve ideal simülasyon
- `day8_noise_effect.py` – Depolarizasyon ve ölçüm gürültüsünün Bell devresine etkisi
- `day12_3qubit_qec.py` – 3-kübitlik Bit-Flip hata düzeltme kodu ve başarım analizi
- `day13_shor_code.py` – 9-kübitlik Shor kodunun depolarizasyon gürültüsü altında testi
- `day14_comparison.py` – Düzeltmesiz, 3-kübitlik ve 9-kübitlik Shor kodlarının karşılaştırmalı analizi

## Kurulum ve Çalıştırma
```bash
pip install qiskit qiskit-aer matplotlib pylatexenc
python day14_comparison.py
