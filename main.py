import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# Parameters
# -------------------------------
wavelength = 633e-9       # wavelength [m] (red HeNe laser)
k = 2 * np.pi / wavelength
z = 0.1                   # propagation distance [m]
N = 512                   # grid size
dx = 10e-6                # pixel pitch [m]
L = N * dx                # physical size [m]
x = np.linspace(-L/2, L/2, N)
y = np.linspace(-L/2, L/2, N)
X, Y = np.meshgrid(x, y)

# -------------------------------
# Step 1: Define Object
# -------------------------------
def create_object():
    """Create a circular aperture object."""
    R = 200e-6   # radius of circle [m]
    obj = np.zeros((N, N))
    obj[np.sqrt(X**2 + Y**2) < R] = 1.0
    return obj

object_amp = create_object()

# -------------------------------
# Step 2: Forward Fresnel Propagation (Hologram)
# -------------------------------
def fresnel_propagation(U0, z, wavelength, dx):
    """Fresnel propagation using Fourier method."""
    N = U0.shape[0]
    k = 2 * np.pi / wavelength
    fx = np.fft.fftfreq(N, d=dx)
    fy = np.fft.fftfreq(N, d=dx)
    FX, FY = np.meshgrid(fx, fy)
    H = np.exp(-1j * np.pi * wavelength * z * (FX**2 + FY**2))
    U1 = np.fft.ifft2(np.fft.fft2(U0) * H)
    return U1

# object field (amplitude only for simplicity)
U0 = object_amp

# Propagate to distance z to create hologram
hologram_field = fresnel_propagation(U0, z, wavelength, dx)
hologram_intensity = np.abs(hologram_field)**2

# -------------------------------
# Step 3: Reconstruction (Back-propagation)
# -------------------------------
reconstructed_field = fresnel_propagation(hologram_field, -z, wavelength, dx)
reconstructed_amp = np.abs(reconstructed_field)

# -------------------------------
# Step 4: Display Results
# -------------------------------
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(object_amp, cmap='gray')
plt.title("Original Object")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(hologram_intensity, cmap='gray')
plt.title("Simulated Hologram")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(reconstructed_amp, cmap='gray')
plt.title("Reconstruction")
plt.axis("off")

plt.tight_layout()
plt.savefig("figures")
plt.show()
# second code
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ========================
# 1. Simple Fresnel Diffraction (static)
# ========================
def fresnel_diffraction(N=256, wavelength=633e-9, z=0.1, dx=10e-6):
    x = np.arange(-N/2, N/2) * dx
    X, Y = np.meshgrid(x, x)
    aperture = np.exp(-((X**2 + Y**2) / (0.2e-3)**2))  # Gaussian aperture

    k = 2 * np.pi / wavelength
    H = np.exp(1j * k / (2*z) * (X**2 + Y**2))
    U1 = aperture * H
    U2 = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(U1)))
    I = np.abs(U2)**2

    plt.figure(figsize=(5,5))
    plt.imshow(I, cmap="inferno")
    plt.title("Fresnel Diffraction Pattern")
    plt.axis("off")
    plt.savefig("fresnel_diffraction.png", dpi=300, bbox_inches="tight")  # save
    plt.show()

# ========================
# 2. Digital Hologram Simulation (static)
# ========================
def hologram_simulation(N=256, wavelength=633e-9, z=0.1, dx=10e-6):
    x = np.arange(-N/2, N/2) * dx
    X, Y = np.meshgrid(x, x)

    object_field = np.exp(-((X-0.2e-3)**2 + (Y+0.1e-3)**2) / (0.1e-3)**2)
    ref_wave = np.exp(1j * 2 * np.pi * X / (20*dx))  # tilted reference
    hologram = np.abs(object_field + ref_wave)**2

    plt.figure(figsize=(5,5))
    plt.imshow(hologram, cmap="gray")
    plt.title("Simulated Digital Hologram")
    plt.axis("off")
    plt.savefig("digital_hologram.png", dpi=300, bbox_inches="tight")  # save
    plt.show()

# ========================
# 3. Hologram Reconstruction (static)
# ========================
def hologram_reconstruction(N=256, wavelength=633e-9, z=0.1, dx=10e-6):
    x = np.arange(-N/2, N/2) * dx
    X, Y = np.meshgrid(x, x)

    object_field = np.exp(-((X-0.2e-3)**2 + (Y+0.1e-3)**2) / (0.1e-3)**2)
    ref_wave = np.exp(1j * 2 * np.pi * X / (20*dx))
    hologram = np.abs(object_field + ref_wave)**2

    k = 2*np.pi / wavelength
    H = np.exp(-1j * k / (2*z) * (X**2 + Y**2))
    U1 = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(hologram * H)))
    I_rec = np.abs(U1)**2

    plt.figure(figsize=(5,5))
    plt.imshow(I_rec, cmap="inferno")
    plt.title("Hologram Reconstruction")
    plt.axis("off")
    plt.savefig("hologram_reconstruction.png", dpi=300, bbox_inches="tight")  # save
    plt.show()

# ========================
# 4. Animated Object Motion (animation)
# ========================
def animate_object_motion(N=256, frames=30, wavelength=633e-9, dx=10e-6):
    x = np.arange(-N/2, N/2) * dx
    X, Y = np.meshgrid(x, x)

    fig, ax = plt.subplots()
    img = ax.imshow(np.zeros((N,N)), cmap="gray", animated=True)
    ax.axis("off")

    def update(frame):
        shift = (frame - frames/2) * 0.05e-3
        object_field = np.exp(-((X-shift)**2 + (Y)**2) / (0.1e-3)**2)
        ref_wave = np.exp(1j * 2 * np.pi * X / (20*dx))
        hologram = np.abs(object_field + ref_wave)**2
        img.set_array(hologram)
        return [img]

    ani = FuncAnimation(fig, update, frames=frames, interval=200, blit=True)
    ani.save("object_motion.gif", writer="pillow")  # save animation
    plt.show()
