import pandas as pd

COLUMNS = ["engine", "cycle", "setting_1", "setting_2", "setting_3"]
COLUMNS += [f"sensor_{i}" for i in range(1, 22)]

def load_train():
    train = pd.read_csv("data/train_FD001.txt", sep=r"\s+", header=None, names=COLUMNS)
    last_cycle = train.groupby("engine")["cycle"].transform("max")
    train["RUL"] = last_cycle - train["cycle"] 
    return train

if __name__ == "__main__":
    train = load_train()
    print(train.shape)
    print(train[["engine", "cycle", "RUL"]].tail())

