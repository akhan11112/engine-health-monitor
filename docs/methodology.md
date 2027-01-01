This document details all the math concepts and general under the hood content of what we are implementing.



**Compression efficiency**



Compressing air will always heat it, the idea is to use the least possible heat to obtain the needed useful work output, without wasting excess energy. However, in practice there is always an excess input to account for pressure and frictional losses, as well as energy lost to auxiliary equipment. This discrepancy is represented by the compression efficiency



1. Perfect outlet temperature



Assuming isentropic compression (With no losses and heat escaping), temperature is determined by pressure alone:	
````math
$$\T_{ideal} = T_{2}  x (P{30} / P{2})^{((k-1)/ k)}$$
````
````
$$\eta = \frac{T_2\left[(P_{30}/P_2)^{(\gamma-1)/\gamma} - 1\right]}{T_{30} - T_2}$$
````

Where:

* P30 / P2: pressure ratio 
* k: ratio of specific heats \~ 1.4



2\. Temperature rises:

&#x09;		 efficiency = (T\_ideal - T2) / (T30 - T2) 



NOTE: Temperature values must be absolute (Kelvin or Rankine). NASA's are in Rankine, so they don't need to be converted.

