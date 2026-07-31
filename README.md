# Intro
This project is aimed at bench power supplies which don't have integrated output switches. Its goals are:
* As simple as possible to achieve the goal. There's no need for a MCU and all of its associated parts
* Low current footprint as it's expected to eventually be hard-wired into the PSU's main PCB
* Robust enough to handle all the usual requirements of a bench PSU
* Will eventually be permanently attached to PSU

The design as it currently stands is not final but an intermediary board to validate the design. Focus and progress is sporadic but ongoing.
The schematic and PCB were designed in Kicad. A PDF of the schematic is available [here](assets/psu-load-switch-schematic.pdf).


# Licence
This repository and its contents are licenced under the CERN-OHL-P v2 open hardware licence and you are free to use it how you want.


# Design calculations
```
VNN3NV04P-E / VND3NV04 thermals:
RDS(on): 120 - 240mR
Rthj-amb SOT-223: 70 C/W
Rthj-amb DPAK: 54 C/W

.120 * 3.22**2 * 70: 87.09456
.240 * 3.22**2 * 70: 174.18912

.120 * 3.22**2 * 54: 67.187232
.240 * 3.22**2 * 54: 134.374464


VND7NV04 / VNN7NV04P-E thermal:
RDS(on): 60 - 120mR
Rthj-amb SOT-223: 96 C/W
Rthj-amb DPAK: 65 C/W

.06 * 3.22**2 * 96: 59.721984
.120 * 3.22**2 * 96: 119.443968

with 2 MOSFETs:
60mR: 14.930496
120mR: 29.860992

.06 * 3.22**2 * 54: 33.593616
.120 * 3.22**2 * 54: 67.187232
```

# Testing
The following is a non-exhaustive list of testing to perform:
  * Full load current range (static and with FETs charging)
  * Fuse voltage drop at full load (~21mA calculated, actual measured above)
  * 5.0SMDJ45CA clamping voltage and current - does it clamp the PSU turn off transient
  * DMP10H400SE voltage drop and thermals
  * 12V zener regulation and zener + R10 current consumption (estimated values in schematic)
  * MIC5283 output voltage
  * MIC5283 line regulation with changes from 12V-45V
  * MIC5283 load regulation with changes from static to FETs charging
  * MIC5283 thermals
  * MIC5283 startup behaviour
  * Input to 74LVC2G14 is within input slew rate specification
  * 74LVC2G14 circuit behaviour (latching soft switch) - confirm output is always low on start up
  * CPC1106N power on to off timing
  * CPC1106N leakage current?
  * Confirm green and red LEDs function as designed
  * VNN7NV04PTR-E turn on / off timing and slew rate
  * VNN7NV04PTR-E turn off transient?
  * VNN7NV04PTR-E current sharing
  * VNN7NV04PTR-E thermals at full load (32.55V + 3.22A)
  * VNN7NV04PTR-E over temperature and status feedback behaviour (likely need a single device to trigger over temperature)


# Testing and design notes
## January 2024
MIC5283 line regulation (measured at constant 25mA load):
Vin: 8V Vout: 5.0208V
Vin: 30.04V Vout: 5.0212V
Line regulation: ((5.0212-5.0208)/(30.04-8)) * 100: 0.00181488203266787659 (remeasure this, seems too low)

MIC5283 load regulation (Vin 8V, no load + 25mA):
No load: 5.0186V
Full load: 5.0209V
((5.0186-5.0209)/5.0209) * 100: -0.04580852038479157123

No appreciable current passes when VCC + GND are reversed on input headers (DMP10H400SE and co function correctly)

The green LED was too bright at about ~3mA so R13 was increased to 1.6K but is still too bright. R13 needs to be increased some more.

## February 2024
Noticed when holding the switch down that a reasonably high current was being consumed (~25mA). This turned out to be shoot through current because when holding down the switch, R1 and R2 caused a voltage divider centered around 2.3V which was being applied to the inverter's input. Changing R2 to 10K, which doesn't affect the switch RC debounce time, produces no appreciable current consumption for U1 when holding it down.

The U1 input rise and fall times were measured and while not stable at a particular value, were over 25nS. U1 has been changed to the inverter with Schmitt Triggers (SN74LVC2G14)