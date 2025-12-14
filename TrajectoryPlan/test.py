import numpy as np
from matplotlib import pyplot

# Generate 10 equally spaced angles
angles = np.linspace(0, 2 * np.pi, 10)

normals = list()
for angle in angles:
    normal = np.array([np.cos(angle), np.sin(angle), 1])
    # 长度归一化
    normal = normal / np.linalg.norm(normal)
    normals.append(normal)

fig = pyplot.figure()
ax = fig.add_subplot(111, projection='3d')

for normal in normals:
    ax.plot([0, normal[0]], [0, normal[1]], [0, normal[2]], '-k')

pyplot.show()
