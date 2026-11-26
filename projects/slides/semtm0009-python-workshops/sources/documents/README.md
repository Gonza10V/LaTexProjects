# Document sources and provenance

The source documents remain at their original local paths and are not copied
into this project. Paths below were inspected on 2026-08-11. Reconfirm access
rights before distributing any source document.

## University of Bristol course material

- `SEMTM0009_materials/CourseWork2/Coursework.pdf`: assessment requirements
- `SEMTM0009_materials/Labs for second half/lab1xpp.pdf`: legacy XPP workflow
- `SEMTM0009_materials/Labs for second half/matcont_slides.pdf`: legacy MatCont workflow
- `SEMTM0009_materials/Labs for second half/worksheet_14april.pdf`: phase-plane and bifurcation exercises
- `SEMTM0009_materials/Week6` through `Week9`: inherited lecture sequence
- Origin root: `/Users/gonzalovidal/Downloads/SEMTM0009_materials`
- Rights: internal teaching material; redistribution status not established
- SHA-256: Coursework `ebedee9b7a311b0ff92853f957517fb8b65b77caf1a36e2b6e4f058a696b1d0b`
- SHA-256: XPP lab `f652ecd052cfdefcd27ffc6c5d2ab443da1de3252c94ebf1b5c25b9d883e2815`
- SHA-256: MatCont slides `967cf46c8dd9ae911fd00bae2ca9b7c68c13a3223895c59404357cd50d777376`
- SHA-256: lab worksheet `916d5a8383e43fbce1e14a9a60504f0ac29e92f939867b53e0e4e328b358474f`

## Applicant-supplied toggle analysis

- `/Users/gonzalovidal/Downloads/toggle-analysis (1).pdf`
- `/Users/gonzalovidal/Downloads/toggle-switch-pauta.pdf`
- `/Users/gonzalovidal/Downloads/toggle-switch-pauta (1).py`
- Use: derivation, nullclines, bistability, and phase-space teaching sequence
- Rights: supplied by the instructor; confirm before external redistribution
- SHA-256: analysis PDF `d433d56e4647cafc69606b69927c2aa0ab2a01a5e35fd09ff71ff28c79d21dad`
- SHA-256: derivation PDF `3fa52e63faca0f38fdba3a3f02f0a8efe657434f8e23ba482c52af9ab1e66525`
- SHA-256: Python source `5400b34ab0d9fb1f1b04a80091a8bc5d27d928c77d66815f763d88e55a7de959`

## Open textbook

- Hiroki Sayama, *Introduction to the Modeling and Analysis of Complex Systems*
- Local copy: `/Users/gonzalovidal/Gonzalo/Synthetic Biology/Bibliography/Introduction to the Modeling and Analysis of Complex Systems .pdf`
- Relevant chapters: 6 (continuous-time modelling), 7 (analysis), 8 (bifurcations)
- Licence: CC BY-NC-SA 3.0; this project uses original explanations and figures
- ISBN: 978-1-942341-09-3
- SHA-256: `acf4a1e855f9b07b743dab17ff0d7f5db3942f9f214585ddfdb8536b95f5cc66`

## Official unit information

- Unit: SEMTM0009, Mathematical Modelling in Biology, Medicine and Public Health
- Catalogue: `https://upc.bristol.ac.uk/unit-programme-catalogue/UnitDetails.jsa?unitCode=SEMTM0009`
- Use: learning outcomes and delivery context

## P1 reduced-neuron foundation (2026-09-30)

- Authoritative teaching source: `SEMTM0009_materials/Week8/lecture_3.pdf`,
  logical slides 19--24 (physical PDF pages 47--56 because slide 22 and slide
  24 contain overlays). Use: the persistent-sodium plus potassium equations,
  current interpretation, analytical nullclines, and phase-plane narrative.
- SHA-256: `cedac6fc990116383c13c3ac20e23abe6b0e6c747a01c9c0fef927fa5e9b31be`.
  The supplied PDF remains at its inherited path and is not duplicated.
- Source discrepancy: the lecture defines generic functions
  \(m_\infty(V)\), \(n_\infty(V)\), and \(\tau_n(V)\), but does not give an
  executable parameter table on slides 19--24. Numerical work therefore uses
  the explicitly named **Izhikevich practical parameter set**, not an implied
  lecture-specific calibration.
- Primary reference: Eugene M. Izhikevich, *Dynamical Systems in Neuroscience:
  The Geometry of Excitability and Bursting* (MIT Press, 2007), official author
  copy: `https://izhikevich.org/publications/dsn.pdf`. Relevant model: the
  persistent sodium plus potassium model. Retrieved 2026-09-30; the remote PDF
  is referenced by URL and is not redistributed here.
- Published executable formulation: Guillaume Girier, *Slow-fast dynamics in
  neuroscience*, HAL record `https://hal.science/hal-04077398`, section 2.3.
  Retrieved 2026-09-30. It states the same practical set and the saddle-node
  reference \(V=-60.933\) mV, \(I=4.5129\) microampere per square centimetre.
- Executable constants (membrane-density convention): \(C=1\) microfarad per
  square centimetre; \(g_L=8\), \(g_{Na}=20\), \(g_K=10\) millisiemens per
  square centimetre; \(E_L=-80\), \(E_{Na}=60\), \(E_K=-90\), \(V_m=-20\),
  \(k_m=15\), \(V_n=-25\), \(k_n=5\) millivolts; and constant
  \(\tau_n=1\) millisecond. Applied current \(I\) is in microamperes per square
  centimetre.
- The equation implementation, rather than a copied PDF, is preserved in
  `python/semtm0009/reduced_neuron.py`; focused numerical checks are in
  `tests/test_p1_reduced_neuron.py`.

## Legacy Workshop 1 teaching reference (2026-10-01)

- Local archive: `archive_build/workshop1/workshop1.pdf`.
- SHA-256: `25b7409ec9174b3f23fc4799ffe7872466bc8c0526193a66f433e46b31e07878`.
- Pages 9--20 were used as a structural reference for the synchronized P1
  slides: model, code translation, time series, phase-space grid, vector field,
  nullclines, trajectories, roots, Jacobian stability, and classified
  equilibria. The new deck regenerates its scientific content from the
  validated reduced-neuron notebook and keeps the legacy PDF unchanged.

## P2 genetic switches, oscillators, and transfer (2026-10-03)

- Legacy practical source: `src/practical2-continuation-systems.tex` and
  `notebooks/instructor/practical2-continuation-systems.ipynb`. The former
  introduced toggle and Brusselator diagnostics; the latter supplied the
  initial multi-seed continuation and matched Brusselator protocol. Both are
  retained as legacy material.
- Toggle teaching sequence: `src/workshop1.tex`, especially its model,
  dimensionless variables, phase portrait, nullclines, and Jacobian. The P2
  notebook keeps the same two-state vector field and adds a parameter-plane map.
- Repressilator analysis: `src/workshop4.tex` and
  `scripts/generate_notebooks.py` (Workshop 4). P2 keeps the same reduced
  three-protein ODE, transient cutoff, peak and FFT diagnostics, while
  clarifying that a third gene changes the repression wiring to a cyclic ring.
- Biological design reference: Gardner, Cantor, and Collins (2000),
  *Construction of a genetic toggle switch in Escherichia coli*, Nature 403,
  339–342, DOI `10.1038/35002131`, PMID `10659857`.
- Biological design reference: Elowitz and Leibler (2000), *A synthetic
  oscillatory network of transcriptional regulators*, Nature 403, 335–338,
  DOI `10.1038/35002125`, PMID `10659856`.
- The P2 toggle and three-state repressilator are deliberately simplified,
  dimensionless teaching models in `python/semtm0009/models.py`. They do not
  reproduce the complete biological constructs or calibrate to either paper.
  All P2 plots are generated by the versioned instructor notebook, rather
  than copied from a publication. The Brusselator is a mathematical transfer
  example rather than a biological circuit comparison.
