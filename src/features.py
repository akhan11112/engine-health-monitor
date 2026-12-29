from load_data import load_train

GAMMA = 1.4

def add_efficiency(data):
    T2, T30 = data["sensor_1"], data["sensor_3"]    
    P2, P30 = data["sensor_5"], data["sensor_7"]
    ideal_rise = T2 * ((P30 / P2) ** ((GAMMA - 1) / GAMMA) -1)
    actual_rise = T30 - T2
    data["efficiency"] = ideal_rise / actual_rise
    return data

if __name__ == "__main__":
    train = add_efficiency(load_train())
    print("Healthy:", train[train["RUL"] > 150]["efficiency"].mean())
    print("Failing:", train[train["RUL"] < 10]["efficiency"].mean()) 
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    


