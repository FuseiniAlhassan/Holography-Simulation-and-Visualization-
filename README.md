# Holography-Simulation-and-Visualization-
![](figures.png)
Digital holography has emerged as a powerful technique in computational optics, enabling the capture, manipulation, and reconstruction of wavefronts from intensity only measurements. Unlike traditional imaging systems that record spatial intensity distributions, holography encodes both amplitude and phase information through interference, allowing for full field reconstruction of three dimensional objects and dynamic scenes. This capability has profound implications for fields ranging from biomedical imaging and optical metrology to data storage and augmented reality.
Central to digital holography is the use of scalar diffraction theory particularly Fresnel and Fourier propagation models to simulate and analyze wavefront evolution. These models provide a computational framework for understanding how light interacts with apertures, objects, and reference waves, and how holograms can be synthetically generated and numerically reconstructed. Despite the theoretical elegance of these methods, their practical implementation often requires careful attention to sampling conditions, propagation distances, and numerical stability.
This work presents a modular simulation suite that explores four foundational components of digital holography and wave optics: (1) Fresnel diffraction of a Gaussian aperture, (2) synthetic hologram formation via object-reference interference, (3) hologram reconstruction through inverse propagation, and (4) dynamic object motion visualized through animated hologram sequences. Each module is implemented in Python using NumPy and Matplotlib, and is designed to be both pedagogically accessible and scientifically rigorous.
By visualizing static and dynamic wavefront behavior, this simulation suite offers a hands on platform for exploring the physics of diffraction, interference, and inverse imaging.
## 📌 Overview
This project presents a modular simulation suite for exploring key phenomena in computational optics, including Fresnel diffraction, digital hologram formation, holographic reconstruction, and dynamic object motion. Each module is implemented in Python using NumPy and Matplotlib, and is designed to be both pedagogically accessible and scientifically rigorous.

## 🧠 Physics Context
- **Fresnel Diffraction**: Simulates near field wave propagation from apertures.
- **Digital Holography**: Models interference between object and reference waves.
- **Hologram Reconstruction**: Recovers object fields via inverse propagation.
- **Object Motion**: Animates lateral shifts in object position and hologram evolution.

## 🚀 Modules
| Module | Description |
|--------|-------------|
| `fresnel_diffraction()` | Visualizes static diffraction pattern of a Gaussian aperture. |
| `hologram_simulation()` | Generates a synthetic digital hologram using object + reference interference. |
| `hologram_reconstruction()` | Reconstructs object field from hologram via back-propagation. |
| `animate_object_motion()` | Creates animated hologram sequence with object translation. |


## 🎯 Educational & Research Value
## This project is ideal for:
• 	Teaching scalar diffraction theory and holography fundamentals.

• 	Demonstrating Fourier optics and wavefront reconstruction.

• 	Prototyping algorithms in computational imaging and phase retrieval.

## 👤 Author
Developed by Alhassan Kpahambang Fuseini
## 📄 License
MIT License.
