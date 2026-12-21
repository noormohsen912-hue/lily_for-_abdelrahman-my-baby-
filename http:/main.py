import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

fig = plt.figure(figsize=(9, 13))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('white')
fig.patch.set_facecolor('white')

colors = ['#ffffff', '#ff0000', '#ff69b4', '#ffffff', '#ff0000']
positions = [(-1.6, 0.6), (-0.8, -0.5), (0, 0.8), (0.8, -0.5), (1.6, 0.6)]

def draw(frame):
    ax.clear()
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-3.5, 3.5)
    ax.set_zlim(0, 5.5)
    ax.axis('off')
    open_amount = 0.9 + np.sin(frame / 12) * 0.35

    # غلاف البوكيه الابيض
    for a in np.linspace(0, 360, 30):
        x = np.linspace(-1.2, 1.2, 20)
        y = np.linspace(-1
