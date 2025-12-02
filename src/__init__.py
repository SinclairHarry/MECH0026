from pathlib import Path
import pandas as pd
from math import cos, sin, radians

S_inf = 3000
r = 0.2

data_path = Path(__file__).parent.parent / "Data"
left_data = data_path / "LeftData"
bottom_data = data_path / "BottomData"
s_data = data_path / "SData"

def FileRead(file_path, name):
    file_name = file_path / name
    df = pd.read_csv(file_name, skipinitialspace=True, header=None)
    df[["X", "XY"]] = df[df.columns[0]].str.split(" ", n=1, expand=True)
    return df["XY"].str.strip(), df["X"].str.strip()
 
def Convergence(data):
    convergence = []
    for i in range(0,len(data)//14-1):
        for j in range(1,14):
            Q_fine = float(data[i*14+j])
            Q_coarse = float(data[(i+1)*14+j])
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

def ConvergenceSection():
    left_df, _ = FileRead(left_data, "LeftData.csv")
    bottom_df, _ = FileRead(bottom_data, "BottomData.csv")
    l_max = MaxIndex(Convergence(left_df))
    b_max = MaxIndex(Convergence(bottom_df))
    print("Left Data Max Convergences:", " %,  ".join(l_max[::-1]), "%")
    print("Bottom Data Max Convergences:", " %,   ".join(b_max[::-1]), "%")

def ExpectedStress(r, theta, a=0.2, s1=3000, s2=1000):
    srr = []
    stt = []
    for i in r:
        try: 
            int(i)
            srr.append(1/2 * (s1 + s2) * (1 - (a**2)/(i**2)) + 1/2 * (s1 - s2) * (1 - 4*(a**2)/(i**2) + 3*(a**4)/(i**4)) * cos(2*theta))
            stt.append(1/2 * (s1 + s2) * (1 + (a**2)/(i**2)) - 1/2 * (s1 - s2) * (1 + 3*(a**4)/(i**4)) * cos(2*theta))
        except:
            pass
    return srr, stt


def __main__():
    ConvergenceSection()
    S11, r = FileRead(s_data, "S11.csv")
    srr, stt = ExpectedStress(r, radians(30))
    #print(srr, stt)
    #print(S11)

if __name__ == "__main__":
    __main__()
