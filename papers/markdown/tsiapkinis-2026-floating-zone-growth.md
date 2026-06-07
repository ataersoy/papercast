---
title: "Development of an open-source heat and mass transfer model for Floating Zone growth"
authors: ["Iason Tsiapkinis", "Kaspars Dadzis"]
year: 2026
venue: "International Journal of Heat and Mass Transfer"
doi: "10.1016/j.ijheatmasstransfer.2026.128378"
source_pdf: "papers/sample/tsiapkinis-2026-ijhmt.pdf"
source_txt: "papers/text/tsiapkinis-2026-floating-zone-growth.txt"
extracted_with: "mineru"
tags: []
---

# Development of an open-source heat and mass transfer model for Floating Zone growth

**Iason Tsiapkinis, Kaspars Dadzis** · **International Journal of Heat and Mass Transfer** · **2026**
**DOI:** 10.1016/j.ijheatmasstransfer.2026.128378
**Sources:** [PDF](../tsiapkinis-2026-ijhmt.pdf) · [TXT](../text/tsiapkinis-2026-floating-zone-growth.txt)

---
Iason Tsiapkinis <sup>∗</sup>, Kaspars Dadzis

Leibniz-Institut für Kristallzüchtung (IKZ), Max-Born-Str. 2, Berlin, 12489, Germany

## A R T I C L E I N F O

Keywords:
Simulation
Heat Transfer
Solidification
Electromagnetism
Crystal growth
Floating zone technique

## A B S T R A C T

The growth of crystals using the Floating Zone (FZ) method involves a complex interplay of heat and mass transfer phenomena, including electromagnetic heating, radiative heat transfer, melt convection, phase change, and complex shapes of phase boundaries. Numerical simulation is key to understanding these coupled phenomena and optimizing growth conditions. Open-source modeling tools provide a flexible foundation for simulating complex crystal growth processes. This work presents a general-purpose small-scale FZ model for the growth of small-diameter crystals, implemented entirely in the open-source software OpenFOAM. The transient, 2D axisymmetric model supports both inductive and optical heating configurations. The framework extends OpenFOAM with custom solvers, boundary conditions, and utilities for electromagnetic fields, heat transfer with internal sources, melt flow with external forces, phase change, and free surface tracking with growth angle enforcement. A simple stepwise coupling approach is followed to solve the multiphysical problem. The model is verified against analytical solutions and validated with literature data, demonstrating accurate prediction of temperature fields, flow patterns, and interface shapes. The new framework offers a flexible, extensible platform for future FZ crystal growth studies.

## 1. Introduction

## 1.1. The Floating Zone process

Production of high-quality single-crystalline materials is critical for the development of a wide range of technological applications. The FZ technique has emerged as an important tool for growing crystalline materials with excellent purity and structural uniformity. In particular, FZ is a crucible-free method, extensively utilized in the search for novel crystalline materials [1], as well as the production of high-quality silicon for various electronic devices [2].

In the FZ process, a feed rod is locally melted to form a suspended (floating) molten zone, which is held in place by surface tension between the solid feed and a growing crystal. The absence of contact between the melt and container materials reduces contamination, resulting in superior crystal quality compared to crucible-based methods [2]. Two main heating methods are employed in the FZ process: inductive and optical. In inductive FZ, radio-frequency (2–3 MHz) induction coils are used to melt electrically conductive materials such as silicon. This method supports a wide range of crystal diameters, from small rods to industrial-scale crystals up to 200 mm (much larger than the central coil hole). While small-diameter growth relies primarily on surface tension for melt stabilization, large-diameter growth requires careful control of the electromagnetic field and heat distribution to maintain zone stability [2,3]. Optical FZ uses high-intensity lamps whose radiation is focused onto the sample by ellipsoidal mirrors or lasers. This configuration provides localized heating, limiting it to small-diameter growth, but is flexible in terms of atmosphere and material, making it ideal for research and material discovery [1,4].

In general, bulk crystal growth and especially the FZ technique consist of a complex multiphysical system in which heat transfer, fluid flow, and phase change interact across free and moving interfaces. Heat is transported simultaneously by conduction in the solid crystal and the liquid melt, by convection within the melt, and by radiation to the surroundings, while mass transport and interface motion are governed by the coupled dynamics of surface tension, buoyancy, and thermocapillary forces.

## 1.2. Numerical modeling of the Floating Zone process

While the FZ technique has been successfully applied to grow single crystals of various materials, it often requires a high level of operator expertise and significant trial and error to achieve reproducible results. Numerical modeling of the growth process can provide predictive insight into critical process parameters, reducing experimental effort and guiding furnace and process design [1,2,5]. FZ modeling presents several challenges due to the strong coupling of multiple physical phenomena that govern the formation and stability of the molten zone [3, 6]. To capture the full behavior of the process, models must solve tightly coupled transport equations across multiple domains, often requiring iterative or staged solution procedures to ensure numerical stability and convergence.

A wide range of specialized numerical models has been developed to investigate the thermal and fluid dynamic behavior in optical FZ growth at small diameters (2–10 mm). Duranceau and Brown [7] present one of the earliest FZ modeling approaches, simulating steadystate heat transfer and melt shape in small-scale silicon optical FZ growth using a 2D-axisymmetric model with the Finite-Element-Method (FEM) and explicit computation of the free melt surface and solid– liquid interfaces. Lan and Kou [8] introduced a control-volume model for small-scale optical FZ of $\mathrm { N a N O } _ { 3 }$ and silicon that coupled heat transfer with buoyancy- and Marangoni-driven melt flow, highlighting the sensitivity of the zone shape to convective effects. In Lan and Tsai [9], they explored different radiative heat input profiles in optical FZ of silicon by modeling the radiation in double-ellipsoid mirror furnaces, coupled with a 3D thermal-capillary model while neglecting the fluid flow. Later, Lan and Yeh [10] presented a 3D Finite-Volume-Method (FVM) simulation of small-scale silicon FZ growth. The model includes heat flow, dopant segregation, and free surface movement. Dossa and Derby [11] presented a comprehensive 2Daxisymmetric model for small-scale optical FZ growth of sapphire, incorporating radiative heat transfer, thermocapillary-driven melt flow, free surface deformation, and solid–liquid interface evolution in a highpressure, single-lamp furnace. The governing equations were solved using FEM with an arbitrary Lagrangian–Eulerian (ALE) formulation to handle mesh deformation and moving boundaries implemented in the open-source software GOMA 6.0 [12].

Several numerical models have been developed for inductively heated FZ growth, specifically for silicon growth, covering a broad range of diameters and physical complexity. One of the first detailed modeling frameworks for large-diameter (4<sup>′′</sup>) FZ silicon growth was introduced by Mühlbauer et al. [13], who developed a 2D-axisymmetrical model incorporating thermo-capillary flow, and electromagnetic forces. The coupled model was solved iteratively using the boundary element method for the electromagnetic field and FEM for heat transfer and unsteady fluid flow, with all phase boundary shapes computed as part of the solution. This model formed the basis for the in-house code FZone, later extended in Ratnieks et al. [6] to simulate an industrialscale (8<sup>′′</sup>) FZ system incorporating the melting and crystallization fronts, a steady-state free surface model, and electromagnetic fields with approximations for the slotted inductors. The model was further extended by Rudevičs et al. [14] to include transient behavior of the phase boundaries to simulate the starting and ending cones of the crystal. Transient 3D melt flow and dopant concentration in the FZ molten zone were studied in Muižnieks et al. [15]. In Surovovs et al. 2022 [16] they incorporated the transient 3D melt flow and dopant concentration model with the previous axisymmetric model for phase boundaries and calculated the full 3D dopant concentration in a silicon crystal. Additionally, in Sabanskis et al. [17] a 3D model for gas-phase doping of the melt from the surrounding atmosphere is presented. Furthermore, in Surovovs et al. 2022 [18] they modeled small-scale (10 mm) inductively heated pedestal growth, a process very similar to $\mathrm { F Z , }$ with a 2D-axisymmetric model for electromagnetic, thermal, and free surface simulations, neglecting melt flow.

Wünscher et al. [19] presented a hybrid 3D-2D model for largediameter (4<sup>′′</sup>) FZ silicon growth, solving the electromagnetic field and radiative heat transfer in full 3D, while treating temperature, fluid flow, and thermal stress in 2D axisymmetry using the FEM software COMSOL Multiphysics. In this model, the solid–liquid interfaces are solved iteratively, while the free melt surface shape is calculated without the influence of fluid flow. Vieira et al. [20] presented a 2D axisymmetrical model for inductively heated FZ and pedestal growth of silicon fibres (3 mm), coupling electromagnetics, heat transfer, fluid flow, and expanding on the work by Wünscher et al. [19] by modeling the influence of the melt flow on the free melt surface together with the solid–liquid interfaces. The model was implemented in COMSOL, and the fluid flow results were compared with OpenFOAM simulations.

Han et al. 2018 [21] present a three-dimensional model for inductively heated FZ silicon crystal growth using OpenFOAM, simulating the temperature distribution together with melt and gas flow, but with fixed phase boundaries. Later, in Han et al. 2020 [22] a model for a 200 mm (8<sup>′′</sup>) FZ process, investigating the influence of the EM field on melt flow and the shape of the solid–liquid interface, is shown. They combined COMSOL for modeling the 3D high-frequency EM field in the complex inductor geometry and OpenFOAM for simulating melt flow, heat transfer, and the shape of the solid–liquid interface, including radiation-to-ambient boundary conditions.

With respect to the coupling between various physical phenomena, FZ growth differs fundamentally from other crucible-based processes in that the melt is stabilized only by surface tension, resulting in a free melt surface with one or more triple points whose geometry directly controls crystal diameter and process stability. In contrast to processes such as Czochralski or Bridgman growth, FZ involves the simultaneous evolution of multiple moving boundaries (melting interface, solidification interface, free melt surface), each governed by different physical constraints. The thermal solution in FZ is therefore inherently coupled to the motion of the free-surface and phase-boundary interfaces. These features make FZ particularly sensitive to numerical inconsistencies in heat fluxes, mass conservation, and interface tracking, and require tight coupling between transport equations and geometry evolution to obtain physically meaningful solutions.

## 1.3. Choice of software tools for crystal growth modeling

A wide range of general-purpose and dedicated software environments is used for crystal growth simulations [23]. Specialized tools are tailored to furnace-scale heat and flow simulations for specific crystal growth processes, while multiphysics packages are applied more broadly to coupled heat, flow, and electromagnetic problems. Additionally, several research groups employ open-source or in-house codes to achieve higher flexibility and transparency for model development.

As was shown in the previous section, FZ models in particular rely on either specialized in-house codes or commercial FEM software such as COMSOL, with only a few exceptions using open-source alternatives. Given the significance of melt flow in FZ growth, computational fluid dynamics (CFD) plays a central role in modeling. The FVM [24] is a robust and versatile approach widely used for simulating fluid dynamics. OpenFOAM, an open- source CFD software package, is widely adopted for its flexibility and modularity in simulating fluid dynamics using FVM [25]. The software encompasses an extensive library of solvers, pre-processing tools, and post-processing utilities.

In addition to the examples of FZ modeling with OpenFOAM [17, 18,20–22,26], the software has also been applied to a range of other crystal growth processes, demonstrating its versatility across different geometries and physical couplings. It has been applied to simulate electromagnetic heating, heat transfer, melt flow, and free surface evolution in methods such as Czochralski [27–31], Top-Seeded Solution Growth [32], and Ribbon-Growth-on-Substrate [33]. Several studies combine OpenFOAM with external tools (e.g., COMSOL or GetDP) for electromagnetic field calculations and employ custom implementations for phase boundary tracking, surface tension, and Marangoni convection [34,35]. These examples demonstrate OpenFOAM’s suitability for simulating the tightly coupled transport phenomena characteristic of crystal growth processes.

## 1.4. Scope of this work

Simulation of the FZ process is challenging due to the complex free boundary problem and coupled physics, and to capture it in research remains difficult, as was discussed above. This work presents a tightly coupled, general-purpose numerical framework for simulating the small-scale FZ process using a two-dimensional axisymmetric finitevolume formulation. The model simultaneously resolves heat transfer, melt flow, and the dynamic evolution of all relevant interfaces, including the melting and solidification interface, as well as the free melt surface. The framework supports multiple heating mechanisms relevant to FZ growth within a unified approach, including high-frequency electromagnetic simulations for inductively heated configurations with complex inductor geometries and localized radiative heating for optical floating zone furnaces. All physical sub-models and interface motions are coupled consistently with the thermal and flow fields. The framework itself is implemented entirely within the open-source software OpenFOAM, extending existing solvers and libraries to handle moving multi-region meshes, free-surface tracking, phase change, and multiphysics coupling (Section 2). To ensure both physical and numerical consistency, each model component and coupling strategy is systematically verified against analytical solutions, simplified benchmark problems, and reference data from the literature (Section 3). After this comprehensive verification the entire framework is applied to a representative optical FZ test case, where key heat and mass transfer phenomena are discussed (Section 4).

## 2. Numerical model

FZ modeling presents several challenges due to the strong coupling of multiple physical phenomena, electromagnetism, heat transfer (via conduction, radiation, and Joule heating), fluid flow in the melt, free surface movement, and phase change (melting and solidification). These phenomena are inherently nonlinear and interdependent. The melt flow is driven by a combination of forces: buoyancy, Marangoni convection, and Lorentz forces resulting from the interaction of the high-frequency magnetic field with the induced current in the melt. Furthermore, the melt flow plays a critical role in shaping the solid– liquid interface and determining impurity distribution [6], while, additionally, surface tension, fluid flow, and electromagnetic pressure govern the curvature of the melt surface.

As illustrated in Fig. 1, the liquid zone is bounded by three critical phase interfaces: the melting interface (MI), the solidification interface (SI), and the FMS. In inductive heating systems for large-diameter silicon, a fourth boundary, the open melting front between the feed rod and gas, also plays a role. The external triple point (ETP), where the crystal, melt, and gas meet, is characterized by a material-specific contact angle that determines the curvature of the zone and must be maintained for stable, constant-diameter growth. Because these boundaries evolve in response to thermal, fluid, and electromagnetic conditions, their coupled dynamics must be accurately modeled and controlled to ensure high-quality crystal growth.

## 2.1. Model description

The numerical model is described based on the schematic representation in Fig. 1, which illustrates the essential geometrical and physical features. The 2D-axisymmteric coordinate system is defined with radial $( r ) ,$ axial (??) and azimuthal (??) directions, and local normal (??) and tangential (??) vectors are shown at relevant boundaries. Main geometric parameters such as crystal radius $r _ { c } ,$ feed radius $r _ { f } ,$ melt height $h _ { \mathrm { m } } ,$ and lengths of the feed rod $l _ { f }$ and grown crystal $l _ { c }$ are indicated. Process parameters, including the growth direction (upward or downward), the feed pushing speed $v _ { f }$ , and the crystal pulling speed $v _ { c } ,$ , are annotated. The model domain is divided into distinct regions: solid (crystal, feed rod) and liquid (melt). For inductively heated $\mathrm { F Z , }$ the electromagnetic field is additionally solved in the atmosphere region. In the case of optically heated $\mathrm { F Z , }$ this region is not considered. Boundaries of the liquid region include the FMS with the internal (ITP) and external (ETP) triple points and solid–liquid interfaces, MI and SI.

*Figure 1: Sketch of the FZ process with annotations of the regions, boundaries, and geometric parameters.*

The numerical model developed in this work builds upon the 2Daxisymmetric OpenFOAM framework described in [36], which was used to study electromagnetic models for high-frequency induction heating. It was demonstrated that the 2D electromagnetic model yields results in good agreement with both three-dimensional (3D) simulations and experimental measurements. The present model retains the 2D formulation and assumes axial symmetry; 3D-specific effects related to inductor geometry or asymmetries in the melt flow are not considered. Furthermore, the surrounding gas atmosphere is neglected, and heat loss to the environment is modeled solely through boundary conditions. Additional simplifying assumptions specific to each submodel (e.g., fluid flow, heat radiation, phase change) are detailed alongside their respective governing equations in the following sections.

## 2.2. Governing equations

## 2.2.1. Electromagnetics

The high-frequency electromagnetic field is solved in both the nonconducting atmospheric region and the conducting solid and liquid regions. The electromagnetic field is modeled using a 2D-axisymmetric formulation based on the vector potential ??<sup>̃</sup> , assuming time-harmonic excitation at angular frequency $\omega = 2 \pi f$ with the frequency $f .$ Following the approach in [36], the field values are decomposed into their real and imaginary parts. For the azimuthal component of the complex magnetic vector potential $( \tilde { \mathbf { A } } = ( 0 , 0 , \tilde { A } _ { \phi } ) )$ , this is written as $\tilde { A } _ { \phi } ~ = ~ A _ { \phi R e } + i A _ { \phi I m } .$ . The electromagnetic field is described in the decomposed, time-harmonic, 2D-axisymmetric formulation as

$$
\begin{array} { l } { { \displaystyle { \frac { 1 } { \mu _ { 0 } } } { \cal A } _ { \phi R e } + \sigma \omega { \cal A } _ { \phi I m } = - j _ { 0 } } } \\ { { \displaystyle { \frac { 1 } { \mu _ { 0 } } } { \cal A } _ { \phi I m } - \sigma \omega { \cal A } _ { \phi R e } = 0 , } } \end{array}\tag{1}
$$

with the electrical conductivity ?? and source current $j _ { 0 } .$ Compared to [36], the electrical conductivity can be different in the solid and liquid regions $\sigma = \sigma _ { s , l }$

The magnetic flux density ??<sup>̃</sup> is computed as the curl of the vector potential [37, ch. 5]:

$$
\tilde { \mathbf { B } } = \nabla \times \tilde { \mathbf { A } } .\tag{2}
$$

Assuming a quasi-static approximation, where the timescale of heat transfer exceeds that of the electromagnetic oscillations, time-averaged quantities are used for coupling with the temperature and momentum equations. The time-averaged volumetric Joule heating is given by [33,38]

$$
\langle q _ { \mathrm { J } } \rangle _ { t } = \frac { 1 } { 2 \sigma } \left. \tilde { \mathbf { j } } \right. ^ { 2 } = \frac { 1 } { 2 \sigma } \left( \left. \mathbf { j } _ { \mathbf { R e } } \right. ^ { 2 } + \left. \mathbf { j } _ { \mathbf { I m } } \right. ^ { 2 } \right) ,\tag{3}
$$

which in 2D yields

$$
\langle q _ { \mathrm { J } } \rangle _ { t } = \frac { 1 } { 2 \sigma } \left( j _ { \phi \mathrm { R e } } ^ { 2 } + j _ { \phi \mathrm { I m } } ^ { 2 } \right) .\tag{4}
$$

The time-averaged Lorentz force acting on the melt is calculated as [33,39]

$$
\langle \mathbf { f } _ { \mathrm { L } } \rangle _ { t } = \frac { 1 } { 2 } \left( \mathbf { j } _ { \mathrm { R e } } \times \mathbf { B } _ { \mathrm { R e } } + \mathbf { j } _ { \mathrm { I m } } \times \mathbf { B } _ { \mathrm { I m } } \right) \ .\tag{5}
$$

In 2D cartesian coordinates with the unit vectors $\mathbf { e } _ { r }$ and $\mathbf { e } _ { z }$ pointing in the ?? and ?? directions respectively, this amounts to

$$
\begin{array} { l } { { \displaystyle \langle { \bf f } _ { \mathrm { L } } \rangle _ { t } = \left. f _ { L , r } \right. _ { t } { \bf e } _ { r } + \left. f _ { L , z } \right. _ { t } { \bf e } _ { z } = \frac { 1 } { 2 } \left( - j _ { \phi \mathrm { R e } } B _ { z \mathrm { R e } } - j _ { \phi \mathrm { I m } } B _ { z \mathrm { I m } } \right) { \bf e } _ { r } } } \\ { { \displaystyle ~ + \frac { 1 } { 2 } \left( j _ { \phi \mathrm { R e } } B _ { r \mathrm { R e } } + j _ { \phi \mathrm { I m } } B _ { r \mathrm { I m } } \right) { \bf e } _ { z } } . } \end{array}\tag{6}
$$

On the outer boundaries of the atmosphere region, a homogeneous Dirichlet condition is applied by setting the magnetic vector potential to zero:

$$
\tilde { A } _ { \phi } = 0 .\tag{7}
$$

This condition is applicable for a sufficiently large computational domain, beyond which the electromagnetic field is negligible, as was verified in Busse et al. [39].

At the inductor surface, an analytical approximation proposed by Westphal et al. [40] is employed. This condition enforces a zero tangential derivative of the product $A _ { \phi R e } r ^ { 1 }$ along the coil boundary:

$$
\frac { \partial \left( A _ { \phi \mathrm { R e } } r \right) } { \partial \tau } = 0 \quad \Rightarrow \quad A _ { \phi \mathrm { R e } } = \frac { C _ { 0 } } { r } ,\tag{8}
$$

where ?? is the local tangential direction on the coil surface, and $C _ { 0 }$ is an integration constant.

The current flowing through the inductor cannot be determined by the vector potential on the inductor or the boundary condition (8) directly [36]. However, the current can be determined using Ampère’s Law, which relates the circulation of the magnetic field ??<sup>̃</sup> along a closed curve <sup></sup> to the enclosed current ??<sup>̃</sup> [37, ch. 5]:

$$
\tilde { I } = \frac { 1 } { \mu _ { 0 } } \oint _ { C } \tilde { \mathbf { B } } \cdot d \mathbf { l } .\tag{9}
$$

This calculation is performed after the simulation; hence, $C _ { 0 }$ is adjusted iteratively to achieve the desired current ?? flowing through the inductor. For comparison with experiments, the RMS value of the complex ??<sup>̃</sup> is used. The derivation for the time-harmonic RMS current is shown in Appendix D.1.

## 2.2.2. Heat transfer

The steady-state heat transfer in the solid (feed rod, crystal) and liquid melt region can be expressed as [41, ch. 3]

$$
\frac { \partial T } { \partial t } + \mathbf { u } \cdot \nabla T - \frac { k } { \rho c _ { p } } \nabla \cdot \left( \nabla T \right) = \frac { 1 } { \rho c _ { p } } \left. q _ { \mathrm { J } } \right. _ { t } ,\tag{10}
$$

where ?? is the temperature, ?? is the thermal conductivity, $\rho$ is the density, $c _ { p }$ is the specific heat capacity and ?? is the velocity, which

corresponds to the fluid velocity in the liquid melt region and to the solid-body translation (pulling/pushing velocity) in the solid regions (feed rod, crystal).

At the external boundaries (FMS, crystal surface, feed rod surface), heat loss is modeled by combined radiative and convective heat transfer to the environment:

$$
- k \frac { \partial T } { \partial \mathbf { n } } = \sigma _ { \mathrm { S B } } \varepsilon \left( T ^ { 4 } - T _ { 0 } ^ { 4 } \right) + h \left( T - T _ { 0 } \right) ,\tag{11}
$$

where $\sigma _ {  { \mathrm { S B } } }$ is the Stefan–Boltzmann constant, ?? the emissivity, ℎ the convective heat transfer coefficient, and $T _ { 0 }$ the ambient temperature.

To model radiation sources as they are used in optical $\mathrm { F Z , }$ the boundary condition (11) is extend by an ambient temperature $T _ { r } ( { \mathbf { z } } )$ with a Gaussian profile with an amplitude $T _ { a }$ and a width of ?? centered around $\mathbf { z } _ { 0 }$ is introduced [8,11]:

$$
- k \frac { \partial T } { \partial \mathbf { n } } = \sigma _ { \mathrm { S B } } \varepsilon \left( T ^ { 4 } - T _ { r } ^ { 4 } ( \mathbf { z } ) \right) + h \left( T - T _ { r } ( \mathbf { z } ) \right) ,\tag{12}
$$

$$
T _ { r } ( { \bf z } ) = T _ { 0 } + T _ { a } \exp \left( - \frac { | { \bf z - z } _ { 0 } | ^ { 2 } } { 2 \alpha ^ { 2 } } \right) .\tag{13}
$$

This formulation with a Gaussian profile serves as a simple representation for heating in an optical floating zone furnace [11]. It should be noted that the use of the same temperature profile $T _ { r } ( { \mathbf { z } } )$ for both the radiation and convection is a modeling simplification. Physically, this assumes the surrounding medium governing the convective heat transfer has the defined temperature field of the radiative source. Using $h ( T - T _ { 0 } )$ as the convective term would be more physically accurate. However, this was chosen as a boundary condition for better comparison with literature cases. For further validation studies, $h ( T - T _ { 0 } )$ should be used as the convective term.

At the far-field solid boundaries (feed rod far, crystal far), either a zero-flux condition or a fixed temperature $T _ { \mathrm { f a r } }$ is applied:

$$
\begin{array} { c } { { \displaystyle \frac { \partial T } { \partial \mathbf n } = 0 } } \\ { { T = T _ { \mathrm { f a r } } . } } \end{array}\tag{14}
$$

(15)

On the solid–liquid interfaces (MI,SI), an isothermal condition is applied:

$$
T = T _ { \mathrm { m } } ,\tag{16}
$$

where $T _ { \mathrm { m } }$ is the material melting temperature. Furthermore, a Stefantype condition [42] is imposed for the interface velocity ?? based on the latent heat flux balance:

$$
\rho _ { S } L \mathbf { n } \cdot \left( \mathbf { v } - \mathbf { v } _ { f , c } \right) = k _ { l } \mathbf { n } \cdot \nabla T | _ { l } - k _ { s } \mathbf { n } \cdot \nabla T | _ { s }\tag{17}
$$

where $k _ { l } , k _ { s }$ are the thermal conductivities of the solid and the liquid region, $\nabla T | _ { l } , \nabla T | _ { s }$ are the temperature gradients on either side of the interface, $\rho _ { s }$ is the density of the solid, ?? is the latent heat, ?? is a unit vector normal to the interface, directed from liquid to solid, and $\mathbf { v } _ { f , c }$ is the pulling/pushing velocity of feed/crystal.

In the present work, thermophysical properties (thermal conductivity, heat capacity, density, and viscosity) are assumed to be constant within each region (solid/ liquid) and evaluated at representative reference temperatures $T _ { m } .$ . The influence of this assumption is discussed in Section 4.1

## 2.2.3. Fluid flow

The governing equations for the melt flow are solved on the liquid melt region and are given by the laminar incompressible Navier–Stokes equations with the Boussinesq approximation for a Newtonian fluid as [24, p. 24] [43]

$$
\nabla \cdot \pmb { u } = 0\tag{18}
$$

$$
\rho \left( \frac { \partial \mathbf { u } } { \partial t } + ( \mathbf { u } \cdot \nabla ) \mathbf { u } \right) = - \nabla p + \eta \nabla ^ { 2 } \mathbf { u } + \rho \mathbf { g } \left[ 1 - \beta ( T - T _ { \mathrm { R e f } } ) \right] + \langle \mathbf { f } _ { \mathrm { L } } \rangle _ { t } ,\tag{19}
$$

where ?? is the fluid density and ?? is the fluid velocity, ?? is the dynamic viscosity of the fluid and ?? is the dynamic pressure, ?? is the gravitational acceleration vector, ?? is the thermal expansion coefficient and $T _ { \mathrm { R e f } }$ is a reference temperature, usually the melting point.

On the FMS, the force balance between the fluid’s momentum and the surface tensions yields boundary conditions for the pressure and the velocity gradient [44]<sup>2</sup>. The normal force balance yields a boundary condition for the pressure $p ,$ including external ambient pressure $\left( p _ { a } \right)$ hydrostatic pressure $( \rho g \cdot z )$ , viscous force $( 2 \eta \left( \bar { \nabla } \cdot \pmb { u } \right) )$ , and surface tension (????):

$$
p = p _ { \mathrm { a } } - \rho \mathbf { g } \cdot z - 2 \eta \left( \bar { \nabla } \cdot \mathbf { u } \right) - \gamma \kappa\tag{20}
$$

Here, ?? is the surface tension coefficient, ∇<sup>̄</sup> is the surface (or tangential) gradient operator and ?? is twice the mean surface curvature given by

$$
\kappa = - { \bar { \nabla } } \cdot \mathbf { n } .\tag{21}
$$

Additionally, from the tangential force balance, a condition for the normal velocity gradient is given by

$$
\eta \pmb { n } \cdot \nabla \pmb { u } = \eta \left( - \left( \bar { \nabla } \cdot \pmb { u } \right) \pmb { n } - \bar { \nabla } \pmb { u } \cdot \pmb { n } \right) + \bar { \nabla } \gamma ,\tag{22}
$$

which includes the viscous forces acting on the FMS from the flow field counteracted by the change of surface tension along the FMS, i.e., the Marangoni effect. Here, $\bar { \nabla } \gamma$ represents the change of surface tension along the surface. For temperature dependent surface tension, this can be written as $\begin{array} { r } { \bar { \nabla } \gamma = \frac { \partial \gamma } { \partial T } \bar { \nabla } T } \end{array}$ , with the thermal Marangoni coefficient $\frac { \partial \gamma } { \partial T } .$

On the solid–liquid boundaries, a no-slip condition is applied:

$$
\mathbf { u } = 0 .\tag{23}
$$

## 2.2.4. Free surface volume correction

In FZ growth, the contact angle ?? at the external triple point (ETP) is a material parameter and has to be imposed for constant diameter growth. The shape of the FMS is therefore governed by the balance of forces (Eqs. (20) and (22)) as well as the contact angle ??. Electromagnetic forces also influence the shape indirectly by acting within the melt volume through the Lorentz force contribution to the flow field. However, imposing both a fixed melt volume and a specific contact angle leads to an over-constrained system, since the melt volume that yields the desired free surface shape is not known a priori [20]. To resolve this, an inflow/outflow boundary condition for the fluid flow velocity ?? is applied on the boundary MI in the melt region, allowing for a controlled inflow or outflow of material to adjust the melt volume during the simulation. The boundary condition is formulated as:

$$
\mathbf { u } \cdot \mathbf { n } = U _ { 0 } \left( \theta _ { a c } - \theta \right) ,\tag{24}
$$

where ?? is the actual contact angle, $\theta _ { a c }$ is the desired angle, and $U _ { 0 }$ is an adjustable factor controlling the inflow/outflow rate. For $\theta _ { a c }  \theta ,$ this condition becomes the no-slip condition (23) with zero velocity. This formulation ensures shape correction of the free surface by volume adjustment and follows a similar approach to Vieira et al. [20], where a mass source is implemented in the melt volume for volume correction.

In the simulation, the melt volume is not known a priori, but constant diameter growth is assumed. If the volume is initially too large, the contact angle exceeds the prescribed growth angle for constantdiameter growth, which, in a real process, would cause the crystal diameter to increase unless compensated for by process control, for example, by decreasing the feed rod pushing speed. This inflow/outflow condition represents a geometric correction mechanism to enforce the prescribed growth angle for constant-diameter Floating Zone growth and is not strictly mass-conservative during the adjustment phase until the desired contact angle is achieved. The associated melt-volume adjustment can be interpreted as implicitly accounting for slightly more or less material being melted from the feed rod during a stabilization phase. The implications and the resulting melt volume changes are discussed in Appendix E. All results discussed in this work correspond to converged contact-angle states $\begin{array} { l l l } { { ( \theta _ { a c } } } & { { = } } & { { \theta ) } } \end{array}$ , for which the inflow vanishes.

## 2.2.5. Mesh movement

Mesh movement is handled by solving a Laplace diffusion equation with mesh velocity ?? and diffusion constant ?? for each region (solid, liquid), ensuring smooth deformation throughout the computational domain:

$$
\nabla \cdot ( \boldsymbol { \cal T } \nabla \mathbf { v } ) = 0\tag{25}
$$

At the surfaces, the following boundary conditions are applied for Eq. (25):

• At the solid–liquid interfaces (SI, MI), the mesh movement is given by the interface velocity calculated in Eq. (17) for both regions (solid, liquid)

• At the FMS, the mesh is updated using the interface-tracking method [44]. From the boundary conditions for pressure (20) and velocity (22), the normal and tangential fluxes are computed on the FMS leading to a residual net flux from which the mesh motion velocity is calculated.

• For the feed rod and crystal surfaces, a slip condition is applied, ensuring a smooth movement of these mesh points

• At the crystal and feed rod far boundaries, the mesh motion is set to zero, ensuring a constant total length

## 2.3. Implementation

The numerical model is implemented using the open-source software OpenFOAM and foam-extend and builds upon existing solvers and libraries commonly employed for multiphysics crystal growth simulations. Appendix B provides an overview of available solvers and libraries relevant to selected crystal growth processes from melt, structured by physical phenomena.

For the implementation of a FZ model, particular emphasis is placed on aspects that are non-trivial from a heat- and mass-transfer perspective, including the treatment of moving solid–liquid interfaces, FMS tracking with enforced contact angle, and the coupling of volumetric and radiative heat sources to the thermal and flow fields. For the interfaces, a sharp, mesh-conforming interface-tracking method is employed in the present work. A stepwise coupling strategy ensures numerical stability in the presence of simultaneous interface motion and multiphysical source terms. Detailed descriptions of specific numerical implementations, discretization schemes, and boundary condition formulations are provided in Appendix C.

## 2.3.1. Coupling procedure

In multiphysics crystal growth modeling, different strategies exist for coupling the governing equations [46]. Monolithic or direct coupling approaches combine all relevant physics into a single nonlinear system, offering strong mathematical consistency and robustness but at the cost of high implementation effort and reduced flexibility. Alternatively, modular or partitioned strategies couple separate solvers across shared boundaries, often exchanging temperature, flux, or stress conditions between domains. These partitioned schemes can be implemented in a one-way manner (passing conditions from one model to another) or in an iterative manner until consistency is reached. In this work we chose a simple stepwise coupling procedure, summarized in Fig. 2. The stepwise coupling approach allows individual subproblems to converge on fixed geometries before interface motion is enabled. This procedure is necessary to improve the stability and convergence of the simulation. The solution procedure begins by specifying the required geometries (melt, crystal, feed rod region), calculating an initial FMS deformation, followed by calculating the heat source through either an electromagnetic simulation or through Eq. (12). Subsequently, an initial temperature and velocity field is acquired by solving the temperature (10) (solid and liquid regions) and fluid flow (19), (18) (liquid region) equations with fixed region boundaries until a steady state is achieved. The movement of the interfaces (SI, MI) and the FMS are enabled, and the current melt height $h _ { m }$ is monitored. The heat source is scaled to counteract deviations from the target melt height. This is done using a simple proportional controller: $\begin{array} { r } { k ^ { t } = k ^ { t - 1 } + k _ { P } ( h _ { m , t a r g e t } - h _ { m } ) , } \end{array}$ with $k _ { E M } ^ { t }$ being a factor in front of the source terms $q _ { J }$ and $f _ { L } , k _ { E M } ^ { t - 1 }$ the factor at a previous time step, and $k _ { P }$ a proportional constant. For the evaluation of final temperature fields and flow structures, all boundaries are fixed after convergence of the coupled procedure to avoid transient numerical artefacts associated with interface tracking (see Appendix G). Specifics on the coupling procedure are mentioned in each simulation case presented in later sections.

*Figure 2: Simplified schematic of the solving procedure for the multiphysics problem.*

## 2.3.2. Mesh generation

Two different mesh generation tools are used in this work, depend ing on the simulation and domain complexity. For simple geometries where only solid and liquid regions are included, structured, hexahedral meshes are created using nemoBlock [47], a wrapper for the blockMesh utility in OpenFOAM. An exemplary mesh of the liquid region at the start of the simulation is shown in Fig. 3(a). The mesh sensitivity for the solid and liquid region has been analyzed and is presented in Appendix F. For more complex geometries, such as those involving EM simulations with an included inductor, tetrahedral, unstructured meshes are more suitable. These are created with objectgmsh [48], a Python wrapper for the mesh generator gmsh [49]. An exemplary mesh is shown in Fig. 3(b). The mesh sensitivity for the mesh involving electromagnetic calculation is presented in previous work [36].

## 2.3.3. Numerical discretization

The gradient and convection terms in the governing equations are discretized using the Gauss linear schemes, which are based on the FVM formulation of the Gauss divergence theorem with linear interpolation [24]. The gradient and convection terms in the governing equations are discretized using the Gauss linear schemes, which are based on the FVM formulation of the Gauss divergence theorem with linear interpolation [24]. For orthogonal meshes, this corresponds to a central-differencing approach with second-order accuracy for smooth fields, while mesh non-orthogonality and grading can reduce the effective order of accuracy [50]. The surface-normal temperature gradients for the boundary condition (17) are evaluated using the Gauss linear corrected scheme, which employs linear interpolation with a non-orthogonality correction, providing second-order accuracy on orthogonal meshes and improved robustness on non-orthogonal meshes. The time derivative is solved with the Euler discretization scheme, which is first-order accurate but robust and unconditionally stable. For pressure–velocity coupling, the pimple algorithm [50, ch.5] is used, which combines the advantages of the SIMPLE and PISO algorithms by performing multiple predictor–corrector steps to ensure stability and convergence in transient simulations.

## 3. Verification

Verification ensures that the numerical implementation described in Section 2.3 correctly solves the governing equations from Section 2.2 as intended. It is essential in numerical modeling to identify and eliminate implementation errors before proceeding to physical validation. In this section, the additions made to OpenFOAM, contact angle volume correction, solid–liquid interface movement, and inductor current evaluation, are verified with simple test cases and comparisons with known solutions and experimental data.

## 3.1. Verification of contact angle boundary condition

The boundary condition described in Section 2.2.4 for adjusting the melt volume to achieve a desired contact angle is verified by comparing it to the 2D-axisymmetric solution of the Young–Laplace equation [3, ch.8] for a liquid column, often used in FZ modeling:

$$
p _ { 0 } - \rho g z = \gamma \kappa ,\tag{26}
$$

where $p _ { 0 }$ is the gauge pressure. The equation neglects the fluid flow and changes in surface tension along the surface.<sup>3</sup> The equation is solved numerically as is described by Wünscher et al. [51] as an initialvalue problem with the contact angle ?? at the ETP, melt height ℎ, and ?? = ?? = 4 mm.

Fig. 4 shows the simulated and calculated FMS shape for different melt heights. The shapes match very closely, and the contact angle corresponds to the prescribed value of 10<sup>◦</sup>, verifying the free-surface modeling based on interface tracking and volume correction (material is Sn in these examples, with the material properties listed in A.1). The slightly larger deviation observed at the smallest melt height ℎ = 4 mm for the upper triple-point (ITP) location originates from differences in its geometric definition: in the Young–Laplace solution, the radial position of the triple point emerges as part of the solution for a prescribed melt height, whereas in the OpenFOAM model it is prescribed through the imposed growth radius. This leads to a small mismatch at the triple point (target $r _ { \mathrm { I T P } } = 4 \mathrm { m m } )$ , which remains below 2.5% and therefore also affects the overall agreement of the interface shape with the simulation.

(a)

(b)

*Figure 3: Example meshes used in this work: (a) Hexahedral starting mesh for a FZ simulation generated with nemoBlock and blockMesh. The minimum cell size is 0.05 mm and (b) Unstructured tetrahedral mesh generated with objectgmsh and gmsh for an EM simulation. The minimum cell size is 0.01 mm.*

*Figure 4: Comparison of free surface shape with analytical Young–Laplace solution. The material is Sn with a contact angle of 10<sup>◦</sup>.*

## 3.2. Verification of solid–liquid interface movement

To verify the implementation of the solid–liquid interface movement due to phase change, a one-dimensional (1D) test case is compared to the analytical solution for solidification presented in Alexiades and Solomon [52, ch. 2.2, 2.4] (see also the example by Dadzis [53, ch. 2.3.2] for a detailed description). This classical Stefan problem provides a 1D solution to Eq. (17) that describes the evolution of the solid–liquid interface ??(??) in an infinite bar initially at temperature $T _ { i } = T _ { H }$ , subject to a temperature difference $T _ { H } > T _ { C }$ applied at the boundaries. Fluid flow and volume change due to density differences are neglected.

The analytical solution is compared with a 1D numerical simulation using a vertical domain with a length of 4 m (see Fig. 5(a)) with 10 cells in the solid and 200 in the liquid region. Sn is used as the material, and zero-flux conditions are applied at the top and bottom. It should be noted that the analytical solution was evaluated for $x ( t =$ $0 ) \ = \ 0 . 0 1 \mathrm { m }$ , to match the initial conditions of the simulation where an interface position of $x ( t ~ = ~ 0 ) ~ = ~ 0 \mathrm { m }$ is not possible due to the finite size of the mesh. As shown in Fig. 5(b), the simulated interface position closely follows the analytical solution over time. In addition, the temperature distribution across the solid and liquid regions exhibits excellent agreement with the analytical profiles at $t \ : = \ : 1 0 \mathrm { h }$ after the onset of solidification as shown in Fig. 5(c). A mesh sensitivity study was performed using half, twice, and four times the reference resolution (10 solid/200 liquid cells), showing differences in interface position below 0.01% after 10 h of simulated time, indicating grid-independent results.

This agreement verifies the accuracy of the solid–liquid phase change model and the associated temperature gradients in a simple case and in the absence of fluid flow. An additional validation study of the solid–liquid phase change implementation under more realistic conditions is presented in Appendix D.3.

## 3.3. Verification of inductor current calculation

The calculation of the inductor current was verified using a simplified case with a circular one-turn coil (coil radius: $r _ { \mathrm { c o i l } } = 1 5$ mm, outer diameter $d _ { o } = 8$ mm, inner diameter $d _ { i } = 6 \mathrm { m m } )$ around a conducting region $( r _ { \mathrm { { c } } } ~ = ~ 3 . 5 \mathrm { { m m } , }$ electrical conductivity $\sigma \ = \ 4 . 3 8 \times 1 0 ^ { 6 } \mathrm { S / m } ) .$ For this, the original emFoam setup [39] was used with a current of $^ { 1 3 0 \mathsf { A } }$ distributed on the coil surface, resulting in a surface current density $J _ { z }$ of $5 . 9 1 \mathrm { A } / \mathrm { m m } ^ { 2 }$ . Fig. 6(a) shows the resulting magnetic flux density distribution and the inductor current density distributed on the inductor.<sup>4</sup> The line integral of the magnetic field (9), evaluated over 100 points along a circular path with ?? = 12 mm around the inductor, yielded a total current of 131.4 A. The slight deviation can be attributed to numerical errors. The current calculation method was also successfully tested on the 3D model in Tsiapkinis et al. [36, sec. 5.3], confirming its application in three dimensions.

(a)

(b)

(c)
*Figure 5: Verification of the 1D Stefan solidification problem: (a) computational domain and discretization (10 cells in the solid, 200 cells in the liquid, Sn material); (b) comparison of the solid–liquid interface position over time; and (c) comparison of the temperature at ?? = 10 h after onset of solidification distribution with the analytical solution by Alexiades and Solomon [52, ch. 2.2, 2.4] (cf. Dadzis [53, ch. 2.3.2]).*

## 3.4. Validation of inductor current

In previous work [36], the 2D-model for inductive heating used in this study is validated with experimental data and compared to a 3Dmodel. In the 2D electromagnetic model, the boundary condition (8) was applied with the constant $C _ { 0 }$ scaled to match the peak magnetic flux density of the validated 3D-model, since the inductor current could not be set directly in the 2D-model. To improve this comparison, the inductor current in the 2D-model is now calculated directly using Eq. (9). Fig. 7 shows a section of the resulting magnetic flux density distribution from the 2D-model in Tsiapkinis et al. [36, section 5.2], together with the points that are used to evaluate the curve integral (9). The resulting current is 108 A (using $C _ { 0 } = 1 . 2 \times 1 0 ^ { - 7 } \mathrm { V s } ) ,  { \mathrm { \Omega } } _ { \mathrm { ~ } } ^ { 5 }$ which is 17% lower than the experimental and 3D model reference value of 130 A. This discrepancy likely stems from geometric simplifications in the 2D model. While the inductor current is underestimated, the resulting magnetic flux density distribution remains of comparable magnitude to experimental and three-dimensional reference cases [36]. The peak field is captured well, whereas the overall field magnitude is up to 15% lower, reflecting limitations of the axisymmetric approximation and the simplified magnetic vector potential boundary condition Eq. (8) used in the 2D model. A simulation with the 2D model at the reference current of 130 A (17% increase in current) shows a 17% increase in the maximum magnetic field amplitude and a 31% increase in Joule heating and Lorentz forces, owing to the quadratic dependence on current. The resulting melt temperature field deviates by 10%. This indicates that the two-dimensional electromagnetic model provides consistent modeling of electromagnetic effects and approximation of thermally relevant effects, whereas quantitative agreement requires calibration with more than a single input parameter.

## 4. Test cases – Floating Zone with NaNO

To validate and demonstrate the capabilities of the current model, a test case is set up, focusing on a radiatively heated optical FZ process, including heat transfer, buoyancy-driven flow with Marangoni convection, and the calculation of both solid–liquid interfaces as well as the FMS shape. This test case has previously been modeled in the literature by Lan and Kou [8] and Dossa and Derby [11]. Specifically, Lan and Kou [8] computed axisymmetric, quasi-steady solutions for the growth of ${ \mathrm { N a N O } } _ { 3 }$ with optical FZ using a control-volume discretization approach, with a mathematical formulation (governing equations and boundary conditions) that is very similar to the one described in this work. The system consists of a crystal and feed rod with a diameter of 4 mm. The growth speed is 52.56 mm∕h. Radiative heating is implemented as a far-field Gaussian profile (13) with ?? = 0.6 cm, $T _ { 0 } = 8 1 3 \mathrm { K }$ and $T _ { \infty } = 2 9 3 \mathrm { K }$ (c.f. Fig. 4 in [8]). The emissivity of solid and liquid is assumed 0.7, and the heat transfer coefficient is $4 . 3 \mathrm { W } / ( \mathrm { m } ^ { 2 } \mathrm { K } )$ . The growth angle of $\mathbf { N a N O _ { 3 } }$ is 2.5°. The same system was calculated by Dossa and Derby [11, sec. 2.3] with a thermo-capillary model using the Galerkin finite-element method.

Several assumptions and simplifications are made in the present work. The lengths of the crystal and feed rod are not stated in either publication and are assumed to be 20 mm each. Furthermore, the thermal far-field condition (on the feed rod far and crystal far boundaries) by Dossa and Derby [11] was set to a Neumann, zero-flux condition, while Lan and Kou [8] imposed a Dirichlet condition with a specified temperature. In the calculation presented here, the Neumann zero-flux condition (14) is applied to the temperature equation on the feed rodfar and crystal-far boundaries. A further simplification has been made by using temperature-independent material properties in this work. The material properties used are listed in Table A.1.

(b)
*Figure 6: Verification of inductor current calculation: (a) Electromagnetic calculation for a coil around a conducting region. Magnetic flux density magnitude |??| and streamlines of the in-phase magnetic flux density are shown. Points are shown in black where the integral (9) is evaluated. (b) Components of in-phase magnetic flux density over the arc length, starting at $x _ { \mathrm { m i n } } .$ Data were smoothed using a moving average over five points.*

(a)

(a)

(b)
*Figure 7: Evaluation of current calculation in the 2D-model from [36]: (a) Magnetic flux density magnitude |??| and streamlines of the in-phase magnetic flux density. Points are shown where the integral (9) is evaluated. (b) Components of in-phase magnetic flux density over the arc length, starting at the inductor tip. Data were smoothed using a moving average over five points.*

The solution procedure outlined in Section 2.3 can be simplified, as the heat source is assumed to be a fixed radiative temperature profile (12) and is not scaled. The following steps summarize the solving procedure:

(a) Initial configuration

(b) After step 2: MI and SI enabled

(c) After step 3: FMS enabled, MI and SI disabled

(d) After setup 4: FMS, MI and SI disabled
*Figure 8: Mesh and interface evolution during the coupling procedure.*

1. Solving Eqs. (10), (18), (19) and calculating the temperature (all regions), pressure, and velocity field (liquid region) distribution using an initial melt height of 5 mm. The boundaries (FMS, MI, SI) are fixed, and the radiative temperature profile (12) is applied at the melt, crystal and feed rod surfaces

2. Enable the movement of the solid–liquid interfaces (MI, SI) by applying the boundary condition (17). The internal triple point (ITP) and ETP can move vertically in the ??-direction along the free surface

3. Once the movement of the MI and SI reaches a steady state, the movement of the FMS is enabled and the boundary conditions (20) and (22) applied. The simultaneous deformation of MI, SI, and FMS works for small deviations and is owed to the pre-computed interface shapes from 2.

4. Continue the calculations until a contact angle of 2.5° is achieved (the volume correction boundary condition (24) is applied at the MI, with $U _ { 0 } = 1 0 ^ { - 5 } \mathrm { m / s } ,$ see Appendix E for more details) and the solid–liquid interfaces have also reached a steady state (i.e., no longer moving)

5. Fix all boundaries and run one iteration to mitigate the issue discussed in Appendix G on the flow field

Fig. 8 shows the mesh and interface evolution at the start of the simulation and at the end of the steps 2, 3, and 4 of the coupling procedure described above. These configurations illustrate the numerical strategy of a iterative solution rather than physical transient evolution. First, only the solid–liquid interfaces (SI, MI) are moved, followed by deformation of the free melt surface (FMS) with fixed SI and MI, and finally by simultaneous motion of all interfaces. During the final step, the lower triple point moves only slightly, which was found to be critical for numerical stability.

A relaxation factor of 0.1 is required for the solid–liquid interface movement, as this was found to provide a stable simulation. The axisymmetric simulation is performed on a hexahedral mesh created using nemoBlock. The mesh for the ${ \mathrm { N a N O } } _ { 3 }$ simulation is set to $( 4 0 \times 4 0 )$ cells for the melt with a grading<sup>6</sup> of 0.25 towards the FMS. This yields a minimum cell size of ${ 1 0 ^ { - 5 } }$ m at the FMS. The mesh in the feed and the crystal are set to (40 × 80) cells, with a grading of 0.125 towards the solid–liquid interfaces to ensure a smooth transition of the cell size from the solid to the liquid phase.

## 4.1. FZ growth without Marangoni convection

Fig. 9 shows a comparison of the OpenFOAM simulation (Fig. 9a) to the simulation of Lan and Kou [8] (Fig. 9b). In the presented case, the Marangoni effect is neglected. The right side of Fig. 9a shows the stream function ?? distribution together with velocity stream lines. The stream function is calculated with the OpenFOAM function stream-Function. The relationship between ?? and the radial velocity ?? and axial velocity $\boldsymbol { v } \left( \mathbf { u } = [ u , v ] ^ { T } \right)$ is given by [8]

$$
u = - \frac { 1 } { \rho _ { l } r } \frac { \partial \psi } { \partial z }\tag{27}
$$

$$
v = \frac { 1 } { \rho _ { l } r } \frac { \partial \psi } { \partial r } ,\tag{28}
$$

where $\rho _ { l }$ is the density of the liquid and ?? is the radius of the melt.

The right side of Fig. 9a shows the temperature distribution in all regions, as well as the computational mesh. The temperature distribution shows a maximum near the center of the melt along the FMS, consistent with the literature. The maximum temperature is 328.39 °C, compared to $3 2 8 . 1 9 ^ { \circ } \mathrm { C }$ in the calculation by Lan and Kou [8], leading to a deviation of less than 1% in the maximum value. The velocity field is dominated by a single vortex centered near the middle of the melt, with upward flow along the free surface. The minimum value of the stream function is − $1 . 7 9 { \times } 1 0 ^ { - 3 } \mathrm { g } / s ,$ , slightly lower (15%) than the value o $\ : \cdot - 2 . 1 1 3 { \times } 1 0 ^ { - 3 } { \bf g } / s \ :$ reported by Lan and Kou [8]. The calculated shapes of the FMS and both solid–liquid interfaces show a qualitative agreement; in both cases, the upper interface (SI) is more strongly deflected than the lower one (MI). The contact angle of $2 . 5 ^ { \circ }$ is achieved at the ETP (more specifically at the first face of the FMS boundary) and the final melt height on the FMS is 2.945 mm. The phase boundary is considered converged when it is no longer moving. By comparing the heat fluxes on the solid and liquid side, the residual heat balance (17) is evaluated. For a converged solution, the right-hand side should be zero as the fluxes from both sides of the interface are equal. Exemplary for this case, the integral heat fluxes on the MI are calculated. The integral of $\kappa _ { l } \mathbf n \cdot \nabla T | _ { \mathbf { \rho } }$ amounts to $2 0 . 3 1 \mathrm { W } / \mathrm { m }$ from the liquid side, and the integral of $\kappa _ { s } \mathbf { n } \cdot \nabla T | _ { s }$ is 20.38 W/m from the solid side resulting in residual interface velocity |??| magnitude of $\leq 1 0 ^ { - 7 } \mathrm { m } / s \left( \leq 5 2 . 5 6 \mathrm { m m / h } \right)$

*Figure 9: Comparison of $\mathrm { N a N O } _ { 3 }$ growth simulation with neglected Marangoni force. Melting point of 306.8 °C, 4 mm diameter, 52.56 cm/h growth speed. (a) OpenFOAM simulation with stream function distribution, velocity streamlines, and temperature distribution. (b) Simulation of the system by Lan Kou [8]. Temperature contours are not the same (Figure reproduced with permission).*

Since an approximation with constant material properties was applied, the influence of temperature on the melt material properties needs to be evaluated. The maximum temperature variation in the melt is approximately $\Delta T \approx 2 0 \mathrm { K }$ . According to temperature-dependent material properties reported by Lan and Kou [8], this corresponds to changes of less than 2% in thermal conductivity and approximately 10% in dynamic viscosity. In the present study, the focus is on the melt flow and the coupled heat-transfer mechanisms and within this context, these variations are considered secondary.

## 4.2. Fz growth with Marangoni convection

Fig. 10c shows the results of the simulation in OpenFOAM in comparison with the literature cases described by Dossa and Derby [11] (Fig. 10a) and Lan and Kou [8] (Fig. 10b). This includes the Marangoni force on the free surface.

Comparing Fig. 10c to Fig. 9a highlights the influence of Marangoni convection on the FZ process. Thermocapillary forces drive the surface flow from the hotter central region towards the cooler solid–liquid interfaces $( \partial \gamma / \partial T < 0 )$ , resulting in two dominant vortices near the FMS, which are characteristic of Marangoni-driven convection in FZ melts. These vortices enhance heat transfer to the solid–liquid interfaces close to the FMS, while reducing heat transfer towards the centre of the melt. As a consequence, the melt zone becomes elongated along the free surface, reaching a melt height of 3.37 mm, and shorter at the centerline. The redistribution of heat leads to a more pronounced convex curvature of both the melting and solidification interfaces towards the melt. In addition, the enhanced convective heat transport results in a lower maximum melt temperature of $3 1 7 . 9 5 ^ { \circ } \mathrm { C }$ compared to the case without Marangoni convection. While a convex solidification interface is generally desirable in optical FZ growth, a more convex solidification interface is commonly associated with increased sensitivity of the growth process to thermal and flow fluctuations [1]. Under unfavorable heat-transfer conditions, this can promote the formation of a solid core in the melt. While convex interfaces are commonly observed in Floating Zone growth, their stabilization typically requires careful control of thermal gradients and melt flow to maintain homogeneous growth conditions.

The temperature distribution compared to the reference simulations of Lan and Kou [8] and Dossa and Derby [11] is similar, with the maximum temperature located 0.4 mm above the melt center along the free surface. The absolute maximum value of $3 1 7 . 9 5 ^ { \circ } \mathrm { C }$ agrees well (<1%) with the values of $3 1 7 . 8 1 ^ { \circ } \mathrm { C }$ and $3 1 7 . 6 2 ^ { \circ } \mathrm { C }$ reported by Dossa and Derby [11] and Lan and Kou [8] respectively. The velocity field in OpenFOAM is characterized by two vortices, with the upper vortex being larger and extending further downward into the melt. This structure is consistent with both reference simulations, although the OpenFOAM results exhibit higher magnitudes of ??. The maximum ?? (bottom vortex) is overestimated by 32%; the minimum ?? (top vortex) by 15%. The predicted phase boundaries are in good qualitative agreement, though the deflection is less pronounced in the OpenFOAM simulation, where it is 1.24 mm at the centerline. The melt height at the free surface matches well, and the prescribed contact angle of 2.5° is achieved.

Overall, a good agreement is obtained between the present simulations and the reference results, both in terms of interface shape and characteristic temperature levels. The remaining differences are limited and can be attributed to several secondary modeling choices. Possible sources of differences between the different models include (i) variations in feed and crystal lengths, which are not specified completely in the reference studies, (ii) the use of temperature-independent material properties in the present work compared to temperature-dependent data in the literature. These deviations will be addressed in future studies involving other test cases.

Fig. 11 shows the local heat flux distribution along the solid– liquid interfaces. The heat flux is evaluated on the liquid side of the interface and defined as positive when directed from the melt towards the interface. By definition, this flux is balanced by the corresponding solid-side contribution according to the Stefan condition Eq. (17) after reaching a steady state. Both the melting and solidification interfaces exhibit increasing heat fluxes towards the triple-point region $( r ~ \approx$ 2 mm), followed by a localized reduction directly at the triple point. The general increase of the interfacial heat flux towards the triple-point region is consistent with the increasing curvature of the convex solid– liquid interface and the associated alignment of the interface normal with the dominant temperature gradient. The heat flux distribution at the crystal (SI) has a flatter profile than the MI, with a rapid increase due to the large curvature near the TP. A flatter interfacial heatflux distribution at the solidification interface generally corresponds to more uniform local solidification conditions, which is favorable for stable interface advancement and reduced lateral thermal gradients in the growing crystal.

*Figure 10: Comparison of $\mathrm { N a N O } _ { 3 }$ simulation with literature cases from (a) [11] and (b) [8] (Figures reproduced with permission). Contours spacing is not the same.*

*Figure 11: Evaluation of heat fluxes on the solidification (SI) and melting (MI) interfaces.*

## 5. Conclusion and outlook

The work presented the development of a general-purpose, multiphysics model for inductive and optical FZ crystal growth at small diameters. While previous models in the literature often focused on individual aspects or relied on commercial or in-house software, this implementation is fully implemented in the open-source library Open-FOAM, enabling extensive customization. The modeling framework is based on the existing OpenFOAM library with solvers, boundary conditions, and utilities relevant to the optical and inductive FZ crystal growth process. These include electromagnetic calculations with current evaluation, multi-region mesh motion with radiative or induced heat sources, and calculations of solid–liquid interfaces and free melt surfaces, taking into account the influence of fluid flow. The present framework resolves the simultaneous and fully coupled evolution of melt flow, heat transfer, free melt surface deformation as well as both solid–liquid interfaces within a single finite-volume formulation. This enables consistent evaluation of interfacial heat fluxes and thermocapillary effects.

Key physical model parts, including the free surface shape, inductor current, and phase change, were verified individually using analytical solutions and simplified setups, with deviations below 2.5% for the free surface calculation, less than 1% for 1D solidification, and around 1% for the current evaluation in complex inductor geometries. Additional validation through comparison with literature data confirmed the model’s accuracy in reproducing temperature distributions, melt flow patterns, and interface shapes in $\mathbf { N a N O _ { 3 } }$ FZ test cases. The simulations demonstrated the influence of Marangoni convection on the heat transfer inside the melt zone shape and consequently the interface shape. The analysis of interfacial heat fluxes shows how thermocapillary-driven flow redistributes thermal gradients along the melting and solidification fronts, leading to increased curvature and non-uniform local solidification conditions near the triple points. Such variations in interfacial heat flux and interface curvature are directly linked to growth stability and crystal quality, as they influence the sensitivity of the process to thermal and flow perturbations, particularly in small-diameter optical FZ growth.

Owing to its generic formulation and explicit treatment of free surfaces and solid/liquid phase boundaries, the framework is directly transferable to related free-surface configurations, such as liquid bridges, hanging droplets, or pedestal growth, where coupled heat and mass transfer analysis is required. Future work can leverage the full potential of OpenFOAM by including temperature-dependent material properties and species transport, such as dopant or impurity concentration. Thanks to the consistent formulation across dimensions in OpenFOAM, extending the current axisymmetric model to full 3D simulations is conceptually straightforward and would enable the study of inherently three-dimensional effects. For the EM simulation, a coupling with a more capable EM model for 3D geometries and higher frequencies could be considered.

To further assess the model’s capabilities and validate the simulated physical phenomena, targeted model experiments are needed that are designed to observe the key phenomena involved in FZ growth and provide reliable direct validation of coupled heat transfer, fluid flow, electromagnetism, and interface dynamics. Such experiments have been already performed and will be addressed in further publications.

<!-- table:flattened (col/row spans collapsed - check vs PDF) -->
| Nomenclature |  |
| --- | --- |
| Symbol | Description |
| $r , z$ | Radial and axial coordinates [m] |
| $\mathbf { n }$ | Unit normal vector at interfaces [] |
| $r _ { c } , r _ { f }$ | Crystal and feed radius [m] |
| $h _ { m }$ | Melt height [m] |
| $v _ { c } , v _ { f }$ | Crystal pulling and feed pushing speed $[ \mathrm { m } s ^ { - 1 } ]$ |
| $T$ | Temperature [K] |
| $T _ { 0 }$ | Ambient temperature [K] |
| $T _ { \mathrm { m } }$ | Melting temperature [K] |
| $k$ | Thermal conductivity $[ \mathrm { W } \mathrm { m } ^ { - 1 } \mathrm { K } ^ { - 1 } ]$ |
| $\rho$ | Density $[ \mathrm { k g } \mathrm { m } ^ { - 3 } ]$ |
| $c _ { p }$ | Specific heat capacity $[ \mathbf { J } \mathbf { k } \mathbf { g } ^ { - 1 } \mathbf { K } ^ { - 1 } ]$ |
| $L$ | Latent heat of fusion $[ \mathrm { J } \mathrm { k g } ^ { - 1 } ]$ |
| $\mathbf { u }$ | Velocity field $[ \mathbf { m } s ^ { - 1 } ]$ |
| $p$ | Pressure [Pa] |
| $\eta$ | Dynamic viscosity [Pa s] |
| $\mathbf { g }$ | Gravitational acceleration $[ \mathrm { m } s ^ { - 2 } ]$ |
| $\beta$ | Thermal expansion coefficient $[ \mathrm { K } ^ { - 1 } ]$ |
| $T _ { \mathrm { R e f } }$ | Reference temperature for Boussinesq approximation [K] |
| $\gamma$ | Surface tension $[ \mathrm { N } \mathrm { m } ^ { - 1 } ]$ |
| $\kappa$ | Twice the mean surface curvature $[ \mathbf { m } ^ { - 1 } ]$ |
| $\partial \gamma / \partial T$ | Thermal Marangoni coefficient $[ \mathrm { N m ^ { - 1 } K ^ { - 1 } } ]$ |
| $\theta$ | contact angle [°] |
| $\sigma$ | Electrical conductivity $[ s \mathbf { m } ^ { - 1 } ]$ |
| $\langle q _ { \mathrm { J } } \rangle _ { t }$ | Time-averaged volumetric Joule heating $[ \mathsf { W } \mathbf { m } ^ { - 3 } ]$ |
| $\langle \mathbf { f } _ { \mathrm { L } } \rangle _ { t }$ | Time-averaged Lorentz force density $[ \mathrm { N } \mathrm { m } ^ { - 3 } ]$ |
| $f$ | Induction frequency [Hz] |

**Table 1:**

## CRediT authorship contribution statement

Iason Tsiapkinis: Writing – original draft, Visualization, Validation, Software, Methodology, Investigation, Conceptualization. Kaspars Dadzis: Writing – review & editing, Supervision, Project administration, Funding acquisition, Conceptualization.

## Declaration of competing interest

The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Acknowledgments

This project has received funding from the European Research Council (ERC) under the European Union’s Horizon 2020 research and innovation programme (grant agreement No 851768).

## Appendix A. Material properties

See Table A.1.

## Appendix B. Relevant OpenFOAM solvers and libraries

Table C.2 provides an overview of available solvers and libraries relevant to selected crystal growth processes from melt, structured by physical phenomena. The table highlights corresponding applications from the literature as well as the specific challenges that need to be addressed for crystal growth modeling.

Material properties used in this work. For $\mathrm { N a N O } _ { 3 }$ all values were taken from [8]. Temperature dependent values were take at the melting temperature $T _ { m } = 5 8 0 \mathrm { K } .$
| Property (Symbol, Unit) | $\mathrm { N a N O } _ { 3 }$ | Tin (Sn) |
| --- | --- | --- |
| Melting point $( T _ { m } , \mathrm { ~ K ~ } )$ | 580 | 505 [54] |
| Density solid $( \rho _ { s } , \mathrm { ~ k g } / \mathrm { m } ^ { 3 } )$ | 2118 | 7179 [55] |
| Density liquid $( \rho _ { l } , ~ \mathrm { k g } / \mathrm { m } ^ { 3 } )$ | 1904 | 6980 [54] |
| Thermal cond. solid $( k _ { s } , \mathrm { ~ W / m ~ K ) ~ }$ | 0.5861 | 60 [55] |
| Thermal cond. liquid $( k _ { l } , \mathrm { ~ W / m ~ K ) ~ }$ | 0.566 | 29 [56] |
| Heat capacity solid $( c _ { p , s } , \mathrm { { J / k g } ~ K ) }$ | 1795.4 | 257 [57] |
| Heat capacity liquid $( c _ { p , l } , \ J / \mathbf { k g } \ \mathrm { K } )$ | 1834.04 | 252.7 [54] |
| Emissivity solid $( \varepsilon _ { s } , - )$ | 0.7 | 0.064 [41] |
| Emissivity liquid $( \varepsilon _ { l } , - )$ | 0.7 | 0.064 [41] |
| Marangoni coeff. $\textstyle ( { \frac { d \gamma } { d T } } , \mathrm { { N } } / \mathrm { { m } } \mathrm { { \mathrm { ~ K } } ) }$ | -5.6e-5 | -1.3e-4 [54] |
| Surface tension $\left( \gamma , \mathrm { N / m } \right)$ | 0.12 | 0.56 [54] |
| Dynamic viscosity $( \eta , \mathrm { k g / m / s } )$ | 3.02e-3 | 2e-3 [54] |
| Thermal expansion coefficient (β, 1/K) | 6.6e-4 | 1e-4 [54] |
| Latent heat $( L , \ J / \mathbf { k g } )$ | 1.82e5 | 5.96e4 [54] |
| Electrical cond. solid $( \sigma _ { s } , { \cal S } / \mathrm { m } )$ |  | 4.38e+6 [54] |
| Electrical cond. liquid $( \sigma _ { l } , \mathbf { \delta } S / \mathbf { m } )$ |  | 2.08e+6 [54] |

**Table 2:**

## Appendix C. Details on the implementation in OpenFOAM

In this work, several existing solvers and libraries are extended or modified to capture the physical phenomena relevant to the FZ crystal growth process. The key components are summarized below.

• The electromagnetic field is computed using the emFoam solver, as described in Busse et al. [39] and validated in Tsiapkinis et al. [36] for FZ modeling, with the boundary condition for the coil current $\left( \ E q . \ ( 8 ) \right)$ . Additional post-processing of the magnetic flux density is performed to evaluate the total current flowing through the inductor per Eq. (9).

• The coupled heat transfer and melt flow are solved using a modified version of chtMultiRegionFoam, a multi-region conjugate-heat transfer solver. The adapted solver chtBoussinesqNemoFoam is extended to support dynamic meshes for all regions with movement of the FMS and the solid–liquid interfaces (MI,SI). The pimple loop has been adapted to account for fluxes due to mesh motion, following the standard approach used in other dynamic mesh solver in OpenFOAM (e.g. pimpleFoam). When the computational mesh moves, a correction to the face fluxes is required to ensure strict conservation by removing the mesh flux. The corrected flux is used consistently in the advection terms of all transported fields (velocity, temperature) in all regions.

• The solver includes source term coupling with the electromagnetic solver emFoam. The source terms for the volumetric Joule heating $q _ { J }$ and Lorentz force $\mathbf { f } _ { L } \ ( \mathrm { E q s . } \ ( 3 ) ,$ (5)) are added to the right-hand-side of the temperature and momentum equations, respectively. These source terms can be scaled during the simulation in order to achieve a target melt height. Under-relaxation is applied to the mesh velocity of the solid–liquid boundary movement to ensure stable evolution of the interface boundaries. At the ETP and ITP, the displacement is constrained to tangential motion only. This prevents mesh distortion and ensures the correct propagation of the melt meniscus shape. Typically, the simulation is initialized with a stationary solution for the temperature, pressure and velocity fields $( \mathrm { i . e . , }$ no mesh movement) to ensure a faster convergence.

• Interface tracking for the FMS is based on the interface-TrackingFvMesh library [44] implementing the boundary conditions (20) and (22). The method accounts for the influence of fluid flow, pressure, and changes in surface tension. The method has previously been used in academic examples, $\mathrm { e . g . , }$ for bubble flow [58] and in modeling ribbon-growth-on substrate crystal growth in Beckstein et al. [33]. While the library includes a weak contact angle condition, it is not suitable for FZ simulations in OpenFOAM, where volume conservation and angle enforcement are contradictory. Eq. (24) is implemented as a velocity boundary condition inside this library, acting as a volume correction to achieve the desired contact angle. To support this, helper functions were added to evaluate the local interface angle from the mesh geometry [45]. Additionally, the Marangoni force is added to the free surface velocity boundary condition as the interfaceTrackingFvMesh library is implemented in an isothermal formulation

Table C.2
OpenFOAM solvers for modeling of selected crystal growth processes from melt. Abbreviations in the third column with references for applications in crystal growth: Floating Zone (FZ), Czochralski (CZ), directional solidification (DS), top-seeded solution growth (TSSG), ribbon growth on substrate (RGS). Challenges marked with \* are addressed in this work.
| Physics | Available solvers | Literature | Challenges |
| --- | --- | --- | --- |
| Heat transfer Multi-domain heat conduction | chtMultiRegionFoam | FZ [17,18,2022,26] | Multi-domain mesh movement* |
| Heat radiation Phase change | externalWallHeatFlux solidificationMeltingSource TSSG [32] Phase change solver [53] | CZ [2731], DS [23], | Moving phase boundaries* |
| Gas and melt flow Incompressible fluid flow | chtMultiRegionFoam | FZ [16,17,20,22,35] CZ [27], DS [23], | Turbulence model selection Multiple forces* |
| Buoyancy - External forces | buoyantBoussinesqFoam | TSSG [32], RGS [33] |  |
| Free surface shape |  |  |  |
| Moving gas-liquid interface - External pressure | interFoam interfaceTracking | FZ [22], TSSG [32], | Sharp interface* Include external forces* |
|  |  | RGS [33] | Boundary conditions* |
|  |  |  |  |
| Electromagnetic |  |  |  |
|  |  |  | - Resolving skin layer* |
|  |  |  |  |
|  |  |  |  |
|  | eddyCurrentFoam [33] |  |  |
| fields |  | CZ [27], | - 3D induction |
|  |  |  |  |
|  |  |  |  |
| Heat induction | emFoam [39] | RGS [33] | coupling* |

**Table 3:**

• Solid–liquid phase-change in OpenFOAM is only available in the enthalpy–porosity formulation as an interface capturing method (volume-of-fluid). While this formulation is well suited for diffuse or volumetric phase-change problems, it is not appropriate for Floating Zone growth, where the FMS and the solid–liquid interfaces are sharply defined and must be tracked explicitly. Therefore, solid–liquid phase change is implemented in the solver for the SI and MI as a sharp interface method according to the Stefan condition in Eq. (17). The resulting interface motion ?? at those interfaces is projected onto the patch points and imposed as a pointMotionU boundary condition in the dynamic mesh solver, resulting in a sharp interface motion consistent with the Stefan condition. The temperature gradients required for the evaluation of the Stefan condition in Eq. (17) are obtained directly from the finite-volume discretization at the solid–liquid interfaces (MI,SI). The interfaces are treated as boundary patches on which an isothermal Dirichlet condition $T \ = \ T _ { \mathrm { m e l t } }$ is imposed. Open-FOAM evaluates the normal temperature gradient at boundary faces using the surface-normal gradient operator snGrad, which computes the gradient based on the difference between the imposed face temperature and the adjacent cell-center temperature projected along the local face normal.

• For simulations involving radiative (optical) heating, a Gaussian heat flux (Eq. (13) profile is applied using the boundary condition gaussianHeatProfile, where the temperature gradient on the boundary is calculated according to (11) and includes convective and radiative heat transfer.

## Appendix D. Additions to verification

## D.1. Time-average current calculation

The RMS current is used for comparison with experiments $I _ { \mathrm { R M S } } =$ $\sqrt { \left. I ^ { 2 } ( t ) \right. }$ . For the derivation, the time-dependent formulation of Eq. (9) can be written as

$$
I ( t ) = \frac { 1 } { \mu _ { 0 } } \oint _ { C } \mathbf { B } ( t ) \cdot d \mathbf { l } .\tag{D.1}
$$

The time-dependent field for ?? can be reconstructed as [53,59]

$$
\mathbf { B } ( t ) = \mathbf { B } _ { \mathrm { R e } } \cos \omega t - \mathbf { B } _ { \mathrm { I m } } \sin \omega t\tag{D.2}
$$

$$
I ( t ) = { \frac { 1 } { \mu _ { 0 } } } \oint _ { C } \mathbf { B } _ { \mathrm { R e } } \cdot d \mathbf { l } \cos \omega t - { \frac { 1 } { \mu _ { 0 } } } \oint _ { C } \mathbf { B } _ { \mathrm { I m } } \cdot d \mathbf { l } \sin \omega t = I _ { \mathrm { R e } } \cos \omega t - I _ { \mathrm { I m } }\tag{cos ????}
$$

(D.3)

Since ${ \left. \cos ^ { 2 } \omega t \right. } _ { t } ~ = ~ { \left. \sin ^ { 2 } \omega t \right. } _ { t } ~ = ~ 0 . 5$ and <sub>⟨</sub>cos ???? sin ????<sub>⟩</sub> = 0 the RMS current can be calculated from the line integrals as

$$
\begin{array} { r l r } {  { I _ { \mathrm { R M S } } = \sqrt {  I ^ { 2 } ( t )  _ { t } } = \frac { 1 } { \sqrt { 2 } } \sqrt { I _ { \mathrm { R e } } ^ { 2 } + I _ { \mathrm { I m } } ^ { 2 } } } } \\ & { } & { = \frac { 1 } { \mu _ { 0 } } \frac { 1 } { \sqrt { 2 } } \sqrt { ( \oint _ { c } \mathbf { B } _ { \mathrm { R e } } \cdot d \mathbf { l } ) ^ { 2 } + ( \oint _ { c } \mathbf { B } _ { \mathrm { I m } } \cdot d \mathbf { l } ) ^ { 2 } } } \end{array}\tag{D.4}
$$

## D.2. Magnetic vector potential boundary condition

Fig. D.12 shows the linear relationship between the constant $C _ { 0 }$ in the inductor boundary condition (Eq. (8)) and the integrated current (Eq. (9) for the simulation in Section 3.4 together with a linear fit.

## D.3. Two-dimensional solidification

To further verify the solid–liquid phase change implementation under more realistic conditions, a 2D melting case adapted from the benchmark study by Wolff and Viskanta [60] is considered. The experiment consists of a square cavity filled with tin, which slowly solidifies due to an imposed horizontal temperature gradient by maintaining different temperatures at the boundaries. The experiment is modeled in

Fig. D.12. Resulting current ?? from curve integral (9) over different values for $C _ { 0 }$ in boundary condition (8).

Fig. D.13. Comparison of interface positions at preselected times between 2D-OpenFOAM simulation (lines) and measurement data (scatter) from tin solidification experiment by Wolff and Viskanta 1988 [60, Fig. 11] (Reproduced with permission).

OpenFOAM with a 2D cavity (see Fig. D.13) with width $W = 8 . 8 9$ cm and height $H = 6 . 6 6 \mathrm { c m }$ . The liquid melt region is on the left side, and the solid region is on the right side. The solid–liquid interface starts at $x _ { I } = 8 . 5$ cm and evolves based on the Stefan condition (17). The mesh consists of $4 0 \times 4 0$ cells in the melt region and $4 0 \times 3 2$ in the solid region. The material properties used in the simulation are shown in Table A.1. The left side of the domain is kept hot at $T _ { \cal H } = 2 3 3 ^ { \circ } \mathrm { C } ,$ , the right side is cool at $T _ { C } = 2 2 9 ^ { \circ } \mathrm { C }$ , and zero heat flux boundary conditions were set for the top and the bottom boundaries, simulating the thermal insulation in the experiment. A no-slip boundary condition is applied for the fluid flow velocity on all boundaries. Initial temperatures of $T _ { i } = T _ { H }$ in the liquid and $T _ { i } = T _ { m }$ in the solid are set. This deviates from the experiment, where the initial temperature of the whole domain is $T _ { i } ~ = ~ T _ { H }$ and the temperature on the cold side is lowered to $T _ { C } ,$ initiating the solidification. In the first 10 s of the simulation, the solid– liquid interface is fixed to calculate a realistic temperature and flow distribution for this starting configuration.

Fig. D.13 compares the simulated solid–liquid interface positions with experimental data (scatter plot) from Wolff and Viskanta [60], demonstrating the model’s ability to capture key aspects of twodimensional solidification. The interface is shown at selected time instants as it progresses from right to left during the solidification process. In both simulation and experiment, the interface movement slows down over time, indicating a decreasing solidification rate. In the experiment, the solidification rate at the bottom is faster than at the top, leading to the interface curvature changing over time. This is also apparent in the simulation, where it is clear that the interface shape is influenced by the fluid flow, leading to higher temperatures at the top of the cavity and lower temperatures at the bottom, and therefore resulting in faster solidification at the bottom part of the cavity. The difference, however, is more pronounced in the experiment, where the bottom solidifies faster than the top, compared to the simulation. As discussed by Wolff and Viskanta [60], this discrepancy between simulations and the experiments likely arises from additional heat losses at the bottom of the experimental apparatus, which are not present in the numerical model.

Fig. D.14. Normed temperature profiles over the melt width $x / W$ at time 0.529 h at different melt heights $y / H .$ . Comparison between 2D-OpenFOAM simulation (lines) and measurement data (scatter) from tin solidification experiment by Wolff and Viskanta 1988 [60, Fig. 12] (Reproduced with permission).

Fig. D.14 compares the normalized temperature profiles $\varTheta \quad = \quad$ $\left( T ( y ) - T _ { m } \right) / \left( T _ { H } - T _ { C } \right)$ inside the melt from simulation and experimental data (scatter plot) from Wolff and Viskanta [60], at $t = 0 . 5 2 9 \mathrm { h }$ at various heights $y / H$ (normalized) over the normalized width $x / W$ Both datasets show qualitatively similar trends, including inflection points along the vertical axis. However, the experimental profiles, particularly the profiles at $y / H = 0 . 1$ and $y / H = 0 . 9$ , exhibit higher local maxima, leading to differences in the temperature trend.

## Appendix E. Transient volume correction

Fig. E.15 shows the evolution of the contact angle at the ITP and the corresponding melt volume for a $\mathrm { N a N O } _ { 3 }$ melt with radius $r = 2$ mm and melt height $h = 4 \mathrm { m m }$ . Because the initial melt volume is too large, the contact angle starts out higher than the prescribed growth angle of 2.5°. The volume correction described in Section 2.2.4 reduces the melt volume until the contact angle at the ITP matches the growth angle. A decrease of the initial melt volume by 13% is required, which is achieved within $\sim 8 \mathrm { s }$ for $U _ { 0 } = 1 0 ^ { - 4 } \mathrm { m / s }$ .

## Appendix F. Mesh sensitivity analysis

A mesh sensitivity analysis was conducted for the liquid region using the case presented in Section 4. Fig. F.16(a) shows the calculated free melt surface shape for different mesh resolutions in the melt region, where the horizontal and vertical resolutions are indicated in the legend. The maximum deviation between the evaluated free surface shapes is below $^ { 1 \% , }$ indicating good mesh independence of the free surface interface tracking. It should be noted that lower-resolution meshes may not be able to capture the free surface shape accurately, as the interface is represented by cell faces of finite size. In addition, the prescribed contact angle in the present implementation is defined locally based on the orientation of the first mesh point adjacent to the free surface. Consequently, coarse meshes can influence the resulting free surface geometry. For this reason, the highest mesh resolution was chosen for the simulations presented in Section 4 to ensure a wellresolved free surface shape. The mesh sensitivity of the thermal solution on the final geometry is assessed via the temperature distribution along the free melt surface, shown in Fig. F.16(b). For this comparison, all boundaries are fixed. The temperature profiles show convergence with increasing mesh resolution, confirming mesh-independent results for the thermal field on the free surface.

(a)

(b)

Fig. E.15. Example of transient free surface volume correction (a) contact angle at ITP and (b) normalized melt volume over time.

(a)

(b)
Fig. F.16. Mesh sensitivity analysis (a) of the FMS shape interface tracking method and (b) temperature profile on the FMS for fixed boundaries. Different mesh sizes $N _ { z } \times N _ { r }$ in the melt region are shown. The first number is the resolution in z direction, the second number in r direction. The mesh used in Section 4 has 80??38 cells in the melt region.

## Appendix G. Numerical issues with the interfaceTracking library

A numerical artefact causing alternating, small-amplitude residual velocities near the free surface is observed in some cases where the interfaceTrackingFvMesh library is used, as shown in the stream function distribution in Fig. G.17(a). This pattern arises from mass flux discretization errors in the library. It was not possible to fully mitigate this issue with the currently available solver settings, therefore this section presents an analysis of this pattern on the relevant physics for FZ growth: free melt surface shape, solid–liquid interface shape, heat fluxes, as well as temperature and fluid flow distribution.

The effect is less pronounced in tetrahedral meshes; however, such meshes are generally less accurate for finite volume methods and are not well-suited for resolving boundary-layer flows, as required in FZ simulations. As can be seen from Fig. 4, the free surface shape agrees well with analytical solutions and therefore the influence of the residual flow on the free surface shape is negligible.

The numerical error of this residual flow is evaluated by comparing the simulation presented in Fig. 9 before the final step, where the FMS was fixed, with a simulation with a fixed FMS on the same geometry (without the interfaceTraking library). In this case, the ETP and ITP are fixed as well. The temperature profile along the FMS is shown in Fig. G.17(b). The profile is influenced by the aforementioned effect, showing numerical fluctuations in the temperature values. The temperature profile of the simulation with a fixed FMS is smooth; the difference between the two profiles is up to 2.2 K at the ETP (z<0). Fig. G.17(c) shows the comparison of the heat fluxes from the melt towards the solid–liquid interfaces $k _ { l } \mathbf n \cdot \nabla T | _ { l }$ for both cases. Locally, the difference between the two cases is up to 6% close to the FMS and this difference leads to a slightly different phase boundary shape, as the heat balance (17) changes. Comparing the integrated value yields −22.85 W/m for the case with interface tracking and −22.59 W/m for the case without interface tracking and a fixed FMS, which is an error of 0.4%.

This analysis shows that while the residual flow clearly influences the flow, the influence on the interface shapes is low. For the evaluation of final temperature fields and flow structures (Section 4), all boundaries are fixed after convergence of the coupled procedure to avoid these transient numerical artefacts associated with interface tracking.

(a) Stream function distribution in the melt, showing unphys ical alternating flows at the FMS

(b) Comparison of temperature profile on the FMS with interface tracking (solid lines) and fixed free surface (dashed lines).

(c) Comparison of heat flux from the melt to the solid-liquid interfaces MI and SI, with interface tracking (solid lines) and fixed free surface (dashed lines).
Fig. G.17. Flow field and heat flux comparison with of numerical issues in the interfaceTrackingLibrary.

## Data availability

Data will be made available on request.

## References

[1] H.A. Dabkowska, A.B. Dabrowski, Floating zone growth of oxides and metallic alloys, in: Handbook of Crystal Growth, Elsevier, ISBN: 978-0-444-63303-3, 2015, pp. 281–329, http://dx.doi.org/10.1016/B978-0-444-63303-3.00008-0.

[2] A. Muiznieks, J. Virbulis, A. Lüdge, H. Riemann, N. Werner, Floating zone growth of silicon, in: Handbook of Crystal Growth, Elsevier, ISBN: 978-0-444-63303-3, 2015, pp. 241–279, http://dx.doi.org/10.1016/B978-0-444-63303-3.00007-9.

[3] T. Duffar (Ed.), Crystal Growth Processes Based on Capillarity: Czochralski, Floating Zone, Shaping and Crucible Techniques, Wiley, ISBN: 978-0-470-71244-3, 2010.

[4] N. Kikugawa, Recent progress of floating-zone techniques for bulk single-crystal growth, Crystals 14 (6) (2024) 552, http://dx.doi.org/10.3390/cryst14060552.

[5] J.J. Derby, F.M. Shuaeib, Crystal growth, bulk: Theory and models, in: Reference Module in Materials Science and Materials Engineering, Elsevier, ISBN: 978-0- 12-803581-8, 2016, pp. 241–279, http://dx.doi.org/10.1016/B978-0-12-803581- 8.01011-0.

[6] G. Ratnieks, A. Muižnieks, A. Mühlbauer, Modelling of phase boundaries for large industrial FZ silicon crystal growth with the needle-eye technique, J. Cryst. Growth 255 (3) (2003) 227–240, http://dx.doi.org/10.1016/S0022-0248(03) 01253-3.

[7] J.L. Duranceau, R.A. Brown, Thermal-capillary analysis of small-scale floating zones: Steady-state calculations, J. Cryst. Growth 75 (2) (1986) 367–389, http: //dx.doi.org/10.1016/0022-0248(86)90051-5.

[8] C.W. Lan, S. Kou, Heat transfer, fluid flow and interface shapes in floating-zone crystal growth, J. Cryst. Growth 108 (1) (1991) 351–366, http://dx.doi.org/10. 1016/0022-0248(91)90383-G.

[9] C.W. Lan, C.H. Tsai, Modeling of ellipsoid mirror furnace for floating-zone crystal growth, J. Cryst. Growth 173 (3) (1997) 561–573, http://dx.doi.org/10.1016/ S0022-0248(96)00971-2.

[10] C. Lan, B. Yeh, Three-dimensional simulation of heat flow, segregation, and zone shape in floating-zone silicon growth under axial and transversal magnetic fields, J. Cryst. Growth 262 (1–4) (2004) 59–71, http://dx.doi.org/10.1016/j.jcrysgro. 2003.09.055.

[11] S.S. Dossa, J.J. Derby, Modeling optical floating zone crystal growth in a high-pressure, single-lamp furnace, J. Cryst. Growth 591 (2022) 126723, http: //dx.doi.org/10.1016/j.jcrysgro.2022.126723.

[12] P.R. Schunk, GOMA 6.0: A full-Newton finite element program for free and moving boundary problems with coupled fluid/solid momentum, energy, mass, and chemical species transport: User’s guide, 2013, https://www.gomafem.com/.

[13] A. Mühlbauer, A. Muižnieks, J. Virbulis, A. Lüdge, H. Riemann, Interface shape, heat transfer and fluid flow in the floating zone growth of large silicon crystals with the needle-eye technique, J. Cryst. Growth 151 (1–2) (1995) 66–79, http: //dx.doi.org/10.1016/0022-0248(95)00027-5.

[14] A. Rudevičs, A. Muižnieks, G. Ratnieks, A. Mühlbauer, T. Wetzel, Numerical study of transient behaviour of molten zone during industrial FZ process for large silicon crystal growth, J. Cryst. Growth 266 (1–3) (2004) 54–59, http: //dx.doi.org/10.1016/j.jcrysgro.2004.02.029.

[15] A. Muižnieks, K. Lacis,¯ B. Nacke, 3D unsteady modelling of the melt flow in the FZ silicon crystal growth process, Magnetohydrodynamics 43 (3) (2007) 377–386, http://dx.doi.org/10.22364/mhd.43.3.9.

[16] K. Surovovs, M. Surovovs, A. Sabanskis, J. Virbulis, K. Dadzis, R. Menzel, N. Abrosimov, Numerical simulation of species segregation and 2D distribution in the floating zone silicon crystals, Crystals 12 (12) (2022) 1718, http://dx.doi. org/10.3390/cryst12121718.

[17] A. Sabanskis, K. Surovovs, J. Virbulis, 3D modeling of doping from the atmosphere in floating zone silicon crystal growth, J. Cryst. Growth 457 (2017) 65–71, http://dx.doi.org/10.1016/j.jcrysgro.2016.04.048.

[18] K. Surovovs, A. Kravtsov, J. Virbulis, Numerical modelling for the diameter increase of silicon crystals grown with the pedestal method, J. Cryst. Growth 563 (2021) 126095, http://dx.doi.org/10.1016/j.jcrysgro.2021.126095.

[19] M. Wünscher, R. Menzel, H. Riemann, A. Lüdge, Combined 3D and 2.5D modeling of the floating zone process with Comsol Multiphysics, J. Cryst. Growth 385 (2014) 100–105, http://dx.doi.org/10.1016/j.jcrysgro.2013.03.052.

[20] L. Vieira, I. Buchovska, I. Tsiapkinis, A. Wintzer, K. Dadzis, R. Menzel, Simulation of crucible-free growth of monocrystalline silicon fibres for mirror suspension in gravitational-wave detectors, J. Cryst. Growth 629 (2024) 127549, http: //dx.doi.org/10.1016/j.jcrysgro.2023.127549.

[21] X.-F. Han, X. Liu, S. Nakano, H. Harada, Y. Miyamura, K. Kakimoto, 3D global heat transfer model on floating zone for silicon single crystal growth, Cryst. Res. Technol. 53 (5) (2018) http://dx.doi.org/10.1002/crat.201700246.

[22] X.-F. Han, X. Liu, S. Nakano, K. Kakimoto, Numerical analysis of dopant concentration in 200 mm (8 inch) Floating Zone silicon, J. Cryst. Growth 545 (2020) 125752, http://dx.doi.org/10.1016/j.jcrysgro.2020.125752.

[23] K. Dadzis, P. Bönisch, L. Sylla, T. Richter, Validation, verification, and benchmarking of crystal growth simulations, J. Cryst. Growth 474 (2017) 171–177, http://dx.doi.org/10.1016/j.jcrysgro.2016.12.091.

[24] H.K. Versteeg, W. Malalasekera, An Introduction to Computational Fluid Dynamics: the Finite Volume Method, second ed., Pearson Education Ltd, Harlow, England; New York, ISBN: 978-0-13-127498-3, 2007.

[25] OpenCFD. Ltd, OpenFOAM v2212, 2022, URL http://www.openfoam.com.

[26] M. Surovovs, M. Sjomkane, J. Virbulis, G. Ratnieks, Numerical modelling of melting front structures during floating zone silicon crystal growth, J. Cryst. Growth 643 (2024) 127788, http://dx.doi.org/10.1016/j.jcrysgro.2024.127788.

[27] D.-X. Du, T. Munakata, Temperature distribution in an inductively heated CZ crucible, J. Cryst. Growth 283 (3–4) (2005) 563–575, http://dx.doi.org/10.1016/ j.jcrysgro.2005.06.048.

[28] O. Pätzold, K. Dadzis, C. Kirmse, D. Weik, L. Büttner, J. Czarske, A. Charitos, Model experiments for melt flow in Czochralski growth of silicon, J. Cryst. Growth 588 (2022) 126656, http://dx.doi.org/10.1016/j.jcrysgro.2022.126656.

[29] A. Krauze, N. Jekabsons,¯ A. Muižnieks, A. Sabanskis, U. Lacis,¯ Applicability of LES turbulence modeling for CZ silicon crystal growth systems with traveling magnetic field, J. Cryst. Growth 312 (21) (2010) 3225–3234, http://dx.doi.org/ 10.1016/j.jcrysgro.2010.07.048.

[30] A. Wintzer, I. Tsiapkinis, S. Püschel, C. Guguschev, K. Dadzis, Validation of a numerical model for Czochralski growth of cesium iodide and calcium fluoride, J. Cryst. Growth 661 (2025) 128155, http://dx.doi.org/10.1016/j.jcrysgro.2025. 128155.

[31] T. Jung, J. Seebeck, J. Friedrich, Combined global 2D–local 3D modeling of the industrial Czochralski silicon crystal growth process, J. Cryst. Growth 368 (2013) 72–80, http://dx.doi.org/10.1016/j.jcrysgro.2013.01.026.

[32] T. Yamamoto, Y. Okano, T. Ujihara, S. Dost, Global simulation of the induction heating TSSG process of SiC for the effects of Marangoni convection, free surface deformation and seed rotation, J. Cryst. Growth 470 (2017) 75–88, http://dx.doi.org/10.1016/j.jcrysgro.2017.04.016.

[33] P. Beckstein, V. Galindo, V. Vukčević, Efficient solution of 3D electromagnetic eddy-current problems within the finite volume framework of OpenFOAM, J. Comput. Phys. 344 (2017) 623–646, http://dx.doi.org/10.1016/j.jcp.2017.05. 005.

[34] K. Dadzis, D. Vizman, J. Friedrich, Unsteady coupled 3D calculations of melt flow, interface shape, and species transport for directional solidification of silicon in a traveling magnetic field, J. Cryst. Growth 367 (2013) 77–87, http: //dx.doi.org/10.1016/j.jcrysgro.2012.12.135.

[35] C. Jin, Y. Okano, H. Minakuchi, S. Dost, Numerical simulation of thermo-solutal Marangoni convection in a floating half-zone with radiation effects under zero gravity, Int. J. Heat Mass Transfer 194 (2022) 123010, http://dx.doi.org/10. 1016/j.ijheatmasstransfer.2022.123010.

[36] I. Tsiapkinis, A. Wintzer, K. Dadzis, Validation of 3D and 2D thermal and electromagnetic models for high-frequency induction heating in crystal growth processes, J. Cryst. Growth 643 (2024) 127800, http://dx.doi.org/10.1016/j. jcrysgro.2024.127800.

[37] J.D. Jackson, Classical Electrodynamics, first ed., Wiley, ISBN: 978-0-471-30932- 1, 1998, URL https://www.wiley-vch.de/de/fachgebiete/naturwissenschaften/ classical-electrodynamics-978-1-119-77076-3.

[38] S. Asai, Electromagnetic Processing of Materials: Materials Processing by Using Electric and Magnetic Functions, in: Fluid Mechanics and Its Applications, vol. 99, Springer Netherlands, Dordrecht, 2012, http://dx.doi.org/10.1007/978-94- 007-2645-1, ISBN: 978-94-007-2644-4 978-94-007-2645-1.

[39] C. Busse, I. Tsivilskiy, J. Hildebrand, J.P. Bergmann, Numerical modeling of an inductively coupled plasma torch using OpenFOAM, Comput. & Fluids 216 (2021) 104807, http://dx.doi.org/10.1016/j.compfluid.2020.104807.

[40] E. Westphal, A. Mühlbauer, A. Muižnieks, Berechnung von elektromagnetischen Feldern in zylindrischen Induktionssystemen mit periodisch geschlitzten Winden, Electr. Eng. 79 (1996) http://dx.doi.org/10.1007/BF01573891.

[41] H.D. Baehr, K. Stephan, Wärme- und Stoffübertragung, seventh ed., Springer-Verlag, Berlin Heidelberg New York, ISBN: 978-3-642-36558-4, 2010, http://dx. doi.org/10.1007/978-3-642-10194-6.

[42] J. Stefan, Über die Theorie der Eisbildung, insbesondere über die Eisbildung im Polarmeere, Ann. Phys. 278 (1891) 269–286, http://dx.doi.org/10.1002/andp. 18912780206.

[43] P. Beckstein, Methodenentwicklung zur Simulation von Strömungen mit freier Oberfläche unter dem Einfluss elektromagnetischer Wechselfelder (Ph.D. thesis), Technische Universität Dresden, 2018, URL https://nbn-resolving.org/urn:nbn: de:bsz:14-qucosa-232474.

[44] Z. Tuković, H. Jasak, A moving mesh finite volume interface tracking method for surface tension dominated interfacial fluid flow, Comput. & Fluids 55 (2012) 70–84, http://dx.doi.org/10.1016/j.compfluid.2011.11.003.

[45] I. Tsiapkinis, Free surface shape calculation using the interfaceTrackingFvMesh class and considering external pressure and fixed contact angles, in: Proceedings of CFD with OpenSource Software, 2022, Nilsson, H., 2022, http://dx.doi.org/ 10.17196/OSCFD#YEAR2022.

[46] J.J. Derby, L. Lun, A. Yeckel, Strategies for the coupling of global and local crystal growth models, J. Cryst. Growth 303 (1) (2007) 114–123, http://dx.doi. org/10.1016/j.jcrysgro.2006.11.343.

[47] nemocrys/nemoblock v1.0.4, URL http://dx.doi.org/10.5281/zenodo.7503821.

[48] nemocrys/objectgmsh v0.12, URL http://dx.doi.org/10.5281/zenodo.8318731.

[49] Gmsh v4.11, URL http://http://gmsh.info/.

[50] C. Greenshields, H. Weller, Notes on Computational Fluid Dynamics: General Principles, CFD Direct Ltd, Reading, UK, 2022.

[51] M. Wünscher, A. Lüdge, H. Riemann, Growth angle and melt meniscus of the RF-heated floating zone in silicon crystal growth, J. Cryst. Growth 314 (1) (2011) 43–47, http://dx.doi.org/10.1016/j.jcrysgro.2010.11.101.

[52] V. Alexiades, A.D. Solomon, Mathematical Modeling of Melting and Freezing Processes, Hemisphere Publishing Corporation, Washington, 1993.

[53] K. Dadzis, Modeling of Directional Solidification of Multicrystalline Silicon in a Traveling Magnetic Field (Ph.D. thesis), Technische Universität Bergakademie Freiberg, 2012, URL https://nbn-resolving.org/urn:nbn:de:bsz:105- qucosa-117492.

[54] T. Iida, R.I.L. Guthrie, The Physical Properties of Liquid Metals, Clarendon Press, Oxford, 1993.

[55] X. Wang, Y. Fautrelle, An investigation of the influence of natural convection on tin solidification using a quasi two-dimensional experimental benchmark, Int. J. Heat Mass Transfer 52 (23–24) (2009) 5624–5633, http://dx.doi.org/10.1016/j. ijheatmasstransfer.2009.05.030.

[56] I.V. Savchenko, S.V. Stankus, A.S. Agadjanov, Measurement of liquid tin heat transfer coefficients within the temperature range of 506–1170 K, High Temp. 49 (4) (2011) 506–511, http://dx.doi.org/10.1134/s0018151x11040171.

[57] VDI-Gesellschaft Verfahrenstechnik und Chemieingenieurwesen (GVC), VDI-Wärmeatlas, Springer Berlin Heidelberg, 2006, http://dx.doi.org/10.1007/978- 3-540-32218-4.

[58] P.S. Weber, H. Marschall, D. Bothe, Highly accurate two-phase species transfer based on ALE Interface Tracking, Int. J. Heat Mass Transfer 104 (2017) 759–773, http://dx.doi.org/10.1016/j.ijheatmasstransfer.2016.08.072.

[59] D.J. Griffiths, Introduction to Electrodynamics, fourth ed., in: Always Learning, Pearson, Boston, 2013, ISBN: 978-0-321-85656-2 978-0-321-84781-2.

[60] F. Wolff, R. Viskanta, Solidification of a pure metal at a vertical wall in the presence of liquid superheat, Int. J. Heat Mass Transfer 31 (8) (1988) 1735–1744, http://dx.doi.org/10.1016/0017-9310(88)90285-2.
