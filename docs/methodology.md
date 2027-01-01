### 1. **Scope**

Examining engines is tricky. Looking inside every single engine is tedious and inefficient. When is the right time to dispense of one? There are 3 classic strategies:

* Servicing an engine every N flights: can be too late for some and wasteful for others. Small manufacturing differences and early wear mean no two engines start their useful life in identical conditions. Additionally, the fault doesn't begin at the same flight in every engine, neither is the fault growth rate identical for each engine.

* Run to failure, i.e. fixing when its already broken: safety risk and huge disruption.

* Predictive: only when its needed, but an accurate judgement model is imperative.


We need a strategy to predict when an engine shows emerging signs of becoming faulty. The problem is that wear is hidden. We need a method to infer engine efficiency from its sensors, to determine its RUL (Remaining Useful Life) and the subsequent actions to take i.e. whether to service or fly.


Our study covers one simulated engine fleet, one operating condition and one engine fault (wear in the high-pressure compressor). It doesn't claim to work on real flights, since that requires data based on real scenarios. However, real datasets have a limitation in that they service engines before failure, the simulation data exists to allow for effective training, since it can safely run engines to failure.


Ultimately, flight count measures the *age* at which an engine fails, but we need the *conditions* which caused it to fail. This is where machine learning comes in.


### 2. Data 


The dataset effectively contains the medical records of the full set of engines. Each row contains one check-up - one engine on one flight and 21 sensor readings for each engine. NASA provides training, testing and RUL datasets. We can use the RUL dataset to compare our training model's effectiveness in predicting using the testing dataset.

There are 20,631 rows in total for 100 different engines. Each row displays the engine's state given the varied sensor readings. The number of rows for each engine displays the number of flights the engine took before eventually failing, and it's symptoms for each of those flights. This gives us a varied dataset since we can learn *conditions* from 100 different engines to see how failure was brought about. We split training + testing by engine, not by row (prevent data leakage), so we can learn about each individual engine in the training stage. 


*Caution:*

As the sensor_11 figure shows inside the figures folder, the readings are noisy shown by the chart's jagged lines. A trend throughout the sensors needs to be examined.


### **3. Target**

We can determine the RUL from the equation below:

````math
RUL = t_{fail} - t
````

where:

* t: current flight for current engine
* $t_{fail}:$ last flight for current engine

However, as sensor_11.png shows, the trend for flights 280-125 is relatively constant, only above approximately 125 flights before failure showcase a useful pattern, so the RUL was capped at 125. This is a judgement however, so errors are measured against a capped RUL.

````math
RUL = min(125, t_{fail}, t)
````

### **4. The Physics**

Just visualising the compressor's outlet temperature rise with wear is not enough. Efficiency is needed to accurately determine the engine's health from its symptoms. It examines: given how much the air was compressed, is it hotter than it should be?

````math
\eta = \frac{ideal temperature rise}{actual temperature rise}
````

* The ideal rise is given by the pressure ratio, accounting for how hard the compressor is working
* The actual rise is what's measured. Reduced due to friction, leakage and disturbed airflow.

We calculated efficiency for each flight, then compared the average: early in life (RUL > 150) with the average in the last 10 flights. This led to an efficiency drop from 0.886 to 0.873 implying a 1.5% increase in work for the same compression when the engine is about fail.
 

**Compression efficiency**


Compressing air will always heat it, the idea is to use the least possible work to obtain the needed useful work output, without wasting excess energy. However, in practice there is always an excess input to account for pressure and frictional losses. This discrepancy is represented by the compression efficiency.



1\. Perfect outlet temperature



Assuming isentropic compression (with no losses and heat escaping), temperature is determined by pressure alone:	

````math
T_{ideal} = T_{2}(P_{30} / P_{2})^{[(\gamma-1)/ \gamma]}
````
Where:

* P_{30} / P_{2}: pressure ratio 
* $$\gamma:$$ ratio of specific heats \~ 1.4


2\. Temperature rises:

````math
\eta = (T_{ideal} - T_{2}) / (T_{30} - T_{2})
````


Combining both gives one formula for isentropic efficiency:

````math
\eta = \frac{T_2\left[(P_{30}/P_2)^{[(\gamma-1)/\gamma}] - 1\right]}{T_{30} - T_2}
````


NOTE: Temperature values must be absolute (Kelvin or Rankine). NASA's are in Rankine, so they don't need to be converted.


````
RUL = engine's last flight - current flight (capped at 125)
````


Using the training dataset, we trained on engines 1-80, then validated our model using engines 81-100.

