#!/usr/bin/env python3

zener_ranges = [11.4, 12, 12.6]
zener_current = 50e-6
voltage_ranges = [x for x in range(12, 46)]

for voltage in voltage_ranges:
  res = list()
  for z_range in zener_ranges:
    res.append((voltage - z_range) / zener_current)
  
  print("voltage: %d resistances: %d, %d, %d" % (voltage, res[0], res[1], res[2]))