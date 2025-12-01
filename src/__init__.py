from pathlib import Path
import pandas as pd

left_data = Path(__file__).parent.parent / "Data/LeftData"
bottom_data = Path(__file__).parent.parent / "Data/BottomData"

def FileRead(file_path, name):
    file_name = file_path / name
    df = pd.read_csv(file_name, skipinitialspace=True)
    print(df)
    df[["X", "XY"]] = df[df.columns[0]].str.split(" ", n=1, expand=True)
    return df["XY"].str.strip()
 
def Convergence(data):
    convergence = []
    for i in range(0,len(data)//13-1):
        for j in range(0,13):
            Q_fine = float(data[i*13+j])
            Q_coarse = float(data[(i+1)*13+j])
            print(Q_fine, Q_coarse)
            diff = (1 - Q_coarse / Q_fine) * 100
            convergence.append(diff)
    return convergence

def MaxIndex(conv, idx=None):
    if idx is None:
        conver = []
        for i in range(0, len(conv)//13):
            max_value = max(conv[i*13:(i+1)*13], key=abs)
            conver.append("{:.1f}".format(max_value))
        return conver
    max_value = max(conv[idx*13:(idx+1)*13], key=abs)
    return "{:.1f}".format(max_value)

def __main__():
    left_df = FileRead(left_data, "LeftData.csv")
    bottom_df = FileRead(bottom_data, "BottomData.csv")
    l_max = MaxIndex(Convergence(left_df))
    b_max = MaxIndex(Convergence(bottom_df))
    print("Left Data Max Convergences:", " %,  ".join(l_max[::-1]), "%")
    print("Bottom Data Max Convergences:", " %,   ".join(b_max[::-1]), "%")

if __name__ == "__main__":
    __main__()
