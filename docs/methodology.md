## **This document details all the math concepts implemented.**



**Compression efficiency**



Compressing air will always heat it, the idea is to use the least possible heat to obtain the needed useful work output, without wasting excess energy. However, in practice there is always an excess input to account for pressure and frictional losses, as well as energy lost to auxiliary equipment. This discrepancy is represented by the compression efficiency



1\. Perfect outlet temperature



Assuming isentropic compression (with no losses and heat escaping), temperature is determined by pressure alone:	

````math
$$T_{ideal} = T_{2}(P_{30} / P_{2})^{[(\gamma-1)/ \gamma]}$$
````
Where:

* P_{30} / P_{2}: pressure ratio 
* $$\gamma:$$ ratio of specific heats \~ 1.4


2\. Temperature rises:

````math
$$\eta = (T_{ideal} - T_{2}) / (T_{30} - T_{2})$$ 
````


Combining both gives one formula for thermal efficiency:

````math
$$\eta = \frac{T_2\left[(P_{30}/P_2)^{[(\gamma-1)/\gamma}] - 1\right]}{T_{30} - T_2}$$
````


NOTE: Temperature values must be absolute (Kelvin or Rankine). NASA's are in Rankine, so they don't need to be converted.


````math
RUL = engine's last flight - current flight (capped at 125)
````

We trained on engines 1-80, then tested on 81-100.

