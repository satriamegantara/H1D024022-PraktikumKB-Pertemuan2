import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# Menyiapkan himpunan Fuzzy
suhu = ctrl.Antecedent(np.arange(0, 41),  'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101), 'kelembapan')
kecepatan = ctrl.Consequent(np.arange(0, 101), 'kecepatan')

# Suhu (°C)
suhu['Dingin'] = fuzz.trimf(suhu.universe, [0,  0, 18])
suhu['Sejuk'] = fuzz.trimf(suhu.universe, [12, 22, 30])
suhu['Panas'] = fuzz.trimf(suhu.universe, [25, 40, 40])

# Kelembapan (%)
kelembapan['Kering'] = fuzz.trimf(kelembapan.universe, [0,   0,  40])
kelembapan['Normal'] = fuzz.trimf(kelembapan.universe, [30,  55,  70])
kelembapan['Lembab'] = fuzz.trimf(kelembapan.universe, [60, 100, 100])

# Kecepatan kipas (0-100)
kecepatan['Lambat'] = fuzz.trimf(kecepatan.universe, [0,   0,  40])
kecepatan['Sedang'] = fuzz.trimf(kecepatan.universe, [25,  50,  75])
kecepatan['Cepat'] = fuzz.trimf(kecepatan.universe, [60, 100, 100])

# Aturan Fuzzy
rule1 = ctrl.Rule(suhu['Dingin'], kecepatan['Lambat'])
rule2 = ctrl.Rule(suhu['Sejuk'] & kelembapan['Normal'], kecepatan['Sedang'])
rule3 = ctrl.Rule(suhu['Sejuk'] & kelembapan['Lembab'], kecepatan['Cepat'])
rule4 = ctrl.Rule(suhu['Panas'] & kelembapan['Kering'], kecepatan['Sedang'])
rule5 = ctrl.Rule(suhu['Panas'] & kelembapan['Normal'], kecepatan['Cepat'])
rule6 = ctrl.Rule(suhu['Panas'] & kelembapan['Lembab'], kecepatan['Cepat'])

engine = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
system = ctrl.ControlSystemSimulation(engine)

system.input['suhu'] = 32
system.input['kelembapan'] = 70
system.compute()

print(system.output['kecepatan'])
kecepatan.view(sim=system)
input("Tekan ENTER untuk melanjutkan")