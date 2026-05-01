import matplotlib.pyplot as plt
import pandas as pd

def plot_data(df):
    if df.shape[1] < 2:
        return None

    fig, ax = plt.subplots()
    df.plot(kind="bar", ax=ax)
    return fig