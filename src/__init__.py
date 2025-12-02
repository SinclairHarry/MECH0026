from pathlib import Path
import pandas as pd
from math import cos, sin, radians
import matplotlib.pyplot as plt
import numpy as np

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

def ExpectedStress(r, theta, a=0.2, s1=1000, s2=3000):
    srr = []
    stt = []
    ttt = []
    for i in r:
        f = float(i) + a
        srr.append((1/2 * (s1 + s2) * (1 - (a**2)/(f**2)) + 1/2 * (s1 - s2) * (1 - 4*(a**2)/(f**2) + 3*(a**4)/(f**4)) * cos(2*theta))/S_inf)
        stt.append((1/2 * (s1 + s2) * (1 + (a**2)/(f**2)) - 1/2 * (s1 - s2) * (1 + 3*(a**4)/(f**4)) * cos(2*theta))/S_inf)
        ttt.append((-1/2 * (s1 - s2) * (1 + 2*(a**2)/(f**2) - 3*(a**4)/(f**4)) * sin(2*theta))/S_inf)
    return srr, stt, ttt


def PlotEVSA(exp, x, sim, title):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x, exp, label="Theoretical", color="blue")
    ax.plot(x, sim/S_inf, label="Simulated", color="red", linestyle="dashed")
    start, end = ax.get_xlim()
    plt.xticks(np.arange(start, end, (end-start)/12))
    plt.legend()
    ax.set_xlabel("Distance from Hole Centre (m)")
    ax.set_ylabel("Stress Ratio (Dimensionless)")
    ax.set_title(title)
    plt.show()


def AnalysisSection():
    S11, r = FileRead(s_data, "S11.csv")
    S22, _ = FileRead(s_data, "S22.csv")
    S12, _ = FileRead(s_data, "S12.csv")
    
    bl_x = r[1:206].astype(float)
    m_x = r[413:618].astype(float)
    b_srr, b_stt, b_ttt = ExpectedStress(bl_x, radians(0))
    m_srr, m_stt, m_ttt = ExpectedStress(m_x, radians(45))
    l_srr, l_stt, l_ttt = ExpectedStress(bl_x, radians(90))

    PlotEVSA(b_srr, bl_x, S11[1:206].astype(float), "Theoretical vs Analytical S_rr/S_inf of Bottom Edge")
    PlotEVSA(m_srr, m_x, S11[413:618].astype(float), "Theoretical vs Analytical S_rr/S_inf of Midline")
    PlotEVSA(l_srr, bl_x, S11[207:412].astype(float), "Theoretical vs Analytical S_rr/S_inf of Left Edge")
    
    PlotEVSA(b_stt, bl_x, S22[1:206].astype(float), "Theoretical vs Analytical S_tt/S_inf of Bottom Edge")
    PlotEVSA(m_stt, m_x, S22[413:618].astype(float), "Theoretical vs Analytical S_tt/S_inf of Midline")
    PlotEVSA(l_stt, bl_x, S22[207:412].astype(float), "Theoretical vs Analytical S_tt/S_inf of Left Edge")
    
    PlotEVSA(b_ttt, bl_x, S12[1:206].astype(float), "Theoretical vs Analytical T_rt/S_inf of Bottom Edge")
    PlotEVSA(m_ttt, m_x, S12[413:618].astype(float), "Theoretical vs Analytical T_rt/S_inf of Midline")
    PlotEVSA(l_ttt, bl_x, S12[207:412].astype(float), "Theoretical vs Analytical T_rt/S_inf of Left Edge")

def __main__():
    # ConvergenceSection()
    AnalysisSection()

    
if __name__ == "__main__":
    __main__()
