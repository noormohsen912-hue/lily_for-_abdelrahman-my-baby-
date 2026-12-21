import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

fig = plt.figure(figsize=(9, 16))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('black')
fig.patch.set_facecolor('black')

def draw_lily(frame):
    ax.clear()
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_zlim(0, 3)
    ax.axis('off')
    z = np.linspace(0, 2, 50)
    ax.plot([0]*50, [0]*50, z, color='green', linewidth=3)
    for i in range(6):
        angle = i * 60 + frame * 2
        theta = np.linspace(0, np.pi, 30)
        r = np.sin(theta) * (1 + frame / 50)
        x = r * np.cos(np.radians(angle))
        y = r * np.sin(np.radians(angle))
        z2 = 2 + np.cos(theta) * 0.5
        ax.plot(x, y, z2, color='pink', linewidth=2)
    ax.set_title("For Abdelrahman", color='white', fontsize=20)

ani = FuncAnimation(fig, draw_lily, frames=100, interval=50)
plt.show()
