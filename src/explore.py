import matplotlib.pyplot as plt
from load_data import load_train

train = load_train()

for engine in [1, 2, 3, 4, 5]:
    data = train[train["engine"] == engine]
    plt.plot(data["RUL"], data ["sensor_11"], label=f"Engine {engine}")

plt.gca().invert_xaxis()
plt.xlabel("Flights left before failure")
plt.ylabel("Compressor outlet static pressure (psia)")
plt.title("Sensor 11 as five engines approach failure")
plt.legend()
plt.savefig("figures/sensor_11.png", dpi=150)
plt.show()