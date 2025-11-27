import marimo as mo

__generated_with = "0.1.0"
app = mo.App()

@app.cell
def __():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    
    # Email: 24f1002750@ds.study.iitm.ac.in
    return mo, plt, np


@app.cell
def __(mo):
    mo.md("# Interactive Data Analysis: Sine Wave Explorer")
    return


@app.cell
def __(mo):
    # Interactive slider to control the frequency of the sine wave
    # This widget's value will be used in subsequent cells
    frequency_slider = mo.ui.slider(start=1, end=10, step=0.5, value=1, label="Frequency")
    frequency_slider
    return frequency_slider,


@app.cell
def __(frequency_slider, np):
    # Data generation dependent on the slider value
    # As the slider changes, this cell re-runs to update 'y'
    x = np.linspace(0, 2 * np.pi, 100)
    freq = frequency_slider.value
    y = np.sin(freq * x)
    return freq, x, y


@app.cell
def __(freq, mo, plt, x, y):
    # Visualization dependent on the generated data
    # This cell re-runs whenever 'x' or 'y' changes
    plt.figure(figsize=(10, 5))
    plt.plot(x, y)
    plt.title(f"Sine Wave with Frequency = {freq}")
    plt.grid(True)
    
    # Dynamic markdown output based on the widget state
    # Explains the current visualization
    explanation = mo.md(f"""
    ### Current State Analysis
    The plot above shows a sine wave with a **frequency of {freq}**. 
    As you increase the frequency using the slider, you will observe more cycles within the same $x$ range $[0, 2\pi]$.
    """)
    
    mo.vstack([plt.gca(), explanation])
    return explanation,


if __name__ == "__main__":
    app.run()
