# P2 validation report

**Current release evidence:** see [P1/P2 canonical teaching release](p1-p2-current-release.md).
The artifact counts, page counts, and checksums below are historical checkpoints.

## Current lecture and transfer revision — 2026-10-03

The main deck now derives its zero-inducer toggle from Lecture 4's induced,
steady-mRNA equations and labels the three-protein repressilator as a teaching
extension of that repression law. Before the Brusselator student task, the
notebook and deck show equations, an original effective-flow diagram, and the
check that internal flows cancel in dx/dt + dy/dt = a - x. The debrief specifies
x > 0 for divided nullclines and shows both x(t) and y(t).
Four optional frames separately cover the production-shutoff protocol,
cooperativity map, candidate Hopf calculation, and corrected orbit evidence.
The production shutoff is distinguished from the lecture's inducer protocol.

The P2 generator regenerated the source. The validator executed a temporary
copy in a clean Python 3.12.13 kernel and confirmed that the source was
unchanged and all **21** inline PNGs matched their exported PNGs byte for byte.
The existing regression suite passed **25 tests**. Repository-local Tectonic
0.17.0 produced the final **30-page** P2 PDF. After a successful project-wide
build, a later project-wide retry ran out of disk space. The final P2-only
layout adjustment was built successfully with the repository-local Tectonic
wrapper and its target option. The log checker found no layout, reference, or
citation diagnostics. All 30 pages were rasterized and inspected in contact
sheets; the final transfer and switching frames were also inspected at 140 dpi.
Fresh remote
Colab execution remains **not_run**.

The requested plots remain at t = 0--40 for both repressilator time-series
panels and t = 60--100 for the left retained-signal panel. They appear on
pages 14 and 18 after the added lecture bridge; peak and FFT calculations
still use the full retained signal from t >= 60.

| Current artifact | SHA-256 |
|---|---|
| Instructor source notebook | 428dfdb6d888b68b1398538712bb5672d33e947bf2233f38bc4e269927ec142d |
| Separately executed notebook | f078c56d2dc07c24bdf8a43fdb39c084c55a57051c55e23c58ce3f3bb96eb329 |
| P2 compiled PDF | 574c0986b7fcc1523798a4b3929eb85fd680c2328fa33eae4295f17f07c0128e |

Current figure inventory (21 PDF/PNG pairs):

- Toggle: p2-toggle-timeseries, p2-toggle-grid, p2-toggle-arrows,
  p2-toggle-nullclines, p2-toggle-roots, p2-toggle-trajectories,
  p2-toggle-basins, p2-toggle-branches, p2-toggle-parameter-map.
- Repressilator: p2-repressilator-timeseries, p2-repressilator-state-space,
  p2-repressilator-equilibrium-sweep, p2-repressilator-amplitude-sweep,
  p2-repressilator-signal.
- Brusselator: p2-brusselator-interactions, p2-brusselator-timeseries,
  p2-brusselator-phase, p2-brusselator-sweep.
- Optional: p2-optional-hysteresis, p2-optional-cooperativity,
  p2-optional-periodic-orbit.

Individual checksums and dimensions are in p2-validation-evidence.json.
The numerical results in the earlier checkpoint table below were reconfirmed
by clean execution; its artifact counts and hashes describe the prior
checkpoint.

## Earlier checkpoint record

Validated 2026-10-03 against Git base `da663fc33ef435748efc9a63ec4a5ccff1a2d4e2` in an already dirty worktree. The P2 source files, figure exports, executed notebook, and deck are new; the legacy Practical 2 notebook and deck remain in place.

## Environment and commands

- Repository-local Tectonic: `./scripts/tectonic.sh --version` → **0.17.0**; pinned `tlextras-2022.0r0` manifest bundle. No toolchain or lockfile mutation.
- Locked project Python: `./scripts/python.sh --version` → **3.12.13**; reused existing `.venv` with `uv run --no-sync`.
- Generated source: `./scripts/python.sh scripts/generate_p2_instructor.py`.
- Clean kernel: `./scripts/python.sh scripts/validate_p2.py` executed a temporary copy, preserved the source hash, and wrote the separate executed notebook. Jupyter localhost sockets required an execution permission escalation; no environment installation or synchronization occurred.
- Regression suite: `./scripts/python.sh -m pytest -q` → **25 passed**.
- Slides: `./scripts/build-project.sh slides semtm0009-python-workshops`; `./scripts/check-latex-log.sh projects/slides/semtm0009-python-workshops` → pass. The P2 log has no Overfull, Undefined, Missing, or LaTeX Error diagnostic. Tectonic emits a nonfatal imported-PDF-version warning.
- Visual review: Ghostscript rasterized **all 26 PDF pages** at 110 dpi. All 26 pages were rasterized again after this edit. Pixel comparison with the previously inspected deck shows changes only on slides 13 and 17; both were inspected at full raster size and have no clipping.
- Fresh remote Google Colab: **not_run**. Structural setup check: full Git ref `4e8ae8d47ad1e2b2b578b4ce6617ea5e604a4aee`, Colab-only installation, local source fallback, unique stable cell IDs, Python 3.12 metadata, and both-mode figure export. Remote package installation and execution are unverified.

The displayed time window on slide 13 is $0\le t\le40$ in both panels. Slide 17's left panel displays $60\le t\le100$; peak and FFT estimates still use the full retained $t\ge60$ signal.

## Numerical evidence

| Model / protocol | Result |
|---|---|
| Toggle, $\alpha_1=\alpha_2=5$, $\beta=\gamma=4$ | Roots $(0.007987,5.000000)$ and $(5.000000,0.007987)$ stable nodes; $(1.299153,1.299153)$ saddle. Maximum root residual $1.12\times10^{-12}$. Analytic/numerical Jacobians and nullclines checked; four matched trajectories approach a stable root. |
| Toggle one-parameter sweep | 141 accepted points on high-$v$ branch, 124 each on the saddle and high-$u$ branches. Failed corrections remain gaps. |
| Toggle two-parameter map | 51×51 samples; 1,762 sampled pairs have three roots and two stable roots. $(0.5,0.5)$ has one stable root; $(5,5)$ has two stable roots. Regime edge is a numerical estimate, limited by grid and bracketing resolution. |
| Repressilator, $\alpha=1$ versus $10$ | Low-$\alpha$ retained trajectory rests; high-$\alpha$ retained trajectory oscillates. Maximum symmetric-equilibrium residual $1.46\times10^{-12}$. Maximum real eigenvalue: $-0.5867$ at $1$, $+0.2454$ at $10$. |
| Repressilator dynamics sweep | At matched solver, initial state, and retained interval $t\ge80$, the $p_1$ range is $3.63\times10^{-13}$ at $\alpha=1$ and $4.84264$ at $\alpha=10$. This is trajectory evidence separate from the equilibrium eigenvalue sweep. |
| Repressilator signal, $t\ge60$ | 36 peaks; mean period $4.95857$, standard deviation $0.01884$; peak frequency $0.201671$, FFT frequency $0.199944$, FFT-bin width $0.005554$ (inverse dimensionless time). Same retained $p_1$ samples used for both. |
| Brusselator, $a=1$ | $(1,b)$ residual at most $4.44\times10^{-16}$. Eigenvalue real parts: $-0.25$ at $b=1.5$, approximately $0$ at $2$, $+0.25$ at $2.5$. Retained $x$ ranges: $0.000386$ versus $2.01832$ under matched integration. |
| Advanced pulse and orbit | A one-unit suppression pulse returns to high-$v$; two units switch to high-$u$. Candidate repressilator Hopf threshold $3\sqrt[3]{2}=3.77976$. Shooting converged at $\alpha=10,10.5$ with periods $4.95826,5.05845$; first corrected closure residual $9.37\times10^{-11}$; nontrivial Floquet magnitudes $0.2166,1.60\times10^{-6}$ and $0.2034,1.26\times10^{-6}$. |

The Brusselator crossing is reported as a **local stability boundary**, not a complete bifurcation characterization. The reduced three-state repressilator is a teaching model and is not calibrated to the historical biological construct.

## Artifacts and checksums

- Instructor source SHA-256: `1d03b815726001ab7489ac3afe29b671334ab079715f126933df878caf456e15`.
- Executed notebook SHA-256: `12cd2a96504ae7d00d0fcd16935416274f49982d7be7c97d2690c4a56b191441`.
- Student deck PDF SHA-256: `146c881ea0474a3129026ff96a5d7f6d5434af035fd5ce89a976b3d5b14170a0`; **26 pages**.
- Figure renderer: `20` PDF/PNG pairs, all 20 exported PNGs byte-identical to their corresponding inline outputs. Full sizes and checksums are also machine-readable in `validation/p2-validation-evidence.json`.

| Figure stem | Notebook cell | PNG SHA-256 | PDF SHA-256 |
|---|---|---|---|
| `p2-toggle-timeseries` | `p2-toggle-timeseries` | `bb98b9b1473f423b7b3465228890b689321b82901e203a5e5d70708a5fb1feca` | `65d4f932c158b97f0c2b85e34f96d91b4a099ed689fc5367d9f4373add3ab393` |
| `p2-toggle-grid` | `p2-toggle-phase` | `87757a51b4ba5a57f187dbd28906e77ac2904929f56db9ff7c5305f469d7047d` | `e918de5b3d9c0c4ca65046f3c4f36d83d3ae4df2c2df84db95c032e01f897c80` |
| `p2-toggle-arrows` | `p2-toggle-phase` | `007c34e93d1e20d2190b22cf3cac77445da7dd8a6f8fb3ae0c779fb56584aade` | `a17121bc4d51bd849f283bd9f6f8b72901d45b69c15d4ec36245805667095718` |
| `p2-toggle-nullclines` | `p2-toggle-phase` | `cecaafea0b8d694596833df2f860cf2fdbac20a420eb642de90983c9bb7a2a80` | `ae343a671b5776b8cb5852dd97f3fd9ddf7ef36621d0973159ad37e4ab66d2c7` |
| `p2-toggle-roots` | `p2-toggle-phase` | `de6a8f257331d660b03b0e93efbf43410255245e55448386dba0604d6fac36f6` | `7d0e3824be983be4749b367f864a93a1fc4c004393c3615cd282ebcec4efd3d7` |
| `p2-toggle-trajectories` | `p2-toggle-phase` | `fe974b88eb28d59e4af08e246686764469ce9c9af1ffb9d20a345cda988abe7c` | `8ce6c5b825647ceadf145dfce367b0c09f6c2596e47e836178f74fa0e5dc2986` |
| `p2-toggle-basins` | `p2-toggle-basins` | `11c001d760d80b6b1365e427b494188e6bc8520fd3e963b6f2c53eebfc8a2d31` | `1ae8639e47e7b12e715d78255e75e91ab6b2f61cdb1752f6915e358d67d2d74e` |
| `p2-toggle-branches` | `p2-toggle-branches` | `b047c11c2d32ccf1670ffd1f02468c95e83a156965edf103ec20474a2cbd6b1d` | `f68e1430a1719d75f73a4425503bb3069ef7653988e20bc31c35261f6010e3de` |
| `p2-toggle-parameter-map` | `p2-toggle-map` | `db1a5d587dbfec12f37a818ade8ec18d0888d38b6deb551c288db302ac78453c` | `d849db1e2619b58c1e171ee39855f0fa11216048e1c672cc6cf720ce14c4b98c` |
| `p2-repressilator-timeseries` | `p2-rep-timeseries` | `cf320c25f896377bbe50191b094e3ba950e41480120371de0fdb1f054ea5f7dd` | `e3b71ec6b17334e3dbd54819ac3f00e54cee3a0b31666bcc55b6c4c60f07fea3` |
| `p2-repressilator-state-space` | `p2-rep-space` | `3eed48253a6477655b9806a9913102beff12f673f95cbfe03b9bd85b3ed66a4b` | `8aa31406b35d67ef6fcee482c91f10d4149ffd4c510274bdc6afd98e59c80c7d` |
| `p2-repressilator-equilibrium-sweep` | `p2-rep-sweep` | `6e2aeb5f47979d03d0aefe298315c0d5c7c3e990a33389cad2db06cce3ac8ee6` | `6db587eaff7962f31fce7984a7179a76d2485d9389c764a953864ea84a9e192d` |
| `p2-repressilator-amplitude-sweep` | `p2-rep-amplitude-sweep` | `4c56a7ad6ee76fc5276f2c1eb6a57a9923871950c30e8f620f30bcab009b61d5` | `0f4fff5c64d5ba5d8e1da887fca3c71401e12f75d0ba32acecf13490a88424da` |
| `p2-repressilator-signal` | `p2-rep-signal-code` | `c936c89b249bd98aad34b4a7553f3720a670624de84e031b95d4a66150bff486` | `855bbbeefa1fc81e27240b4f744c8b5e1effac28fcbd3ce50f3d5c7c1e524dcb` |
| `p2-brusselator-timeseries` | `p2-bruss-matched` | `3530674d6f2cb425291d4eb7eac49edb85130a6796c4e496cdc957c9b5cede78` | `c312c593bb9710deba087ddd1244baa9e80dfa4649b0b58bb94d2e9a2beabf0d` |
| `p2-brusselator-phase` | `p2-bruss-phase` | `044c790213f89f384f805f7b934dd5880d919ce264fe9a081ed9631483077961` | `88fb61c3d0e744a57c9cc35977359fe45569f6a17d91dbce1f67205b775dd987` |
| `p2-brusselator-sweep` | `p2-bruss-sweep` | `5393d50860ef319571da17943b798614390788f55f4283c256eec6a416f47ee8` | `295e12476ed7a0e486c50e1fe840e1338b0d29895e9a9118f36b711fb12a90a2` |
| `p2-optional-hysteresis` | `p2-optional-hysteresis` | `812f07ba95cc2d6607525caabe45b9c2e89a760bd41817ae85bd03fa32885ffb` | `9ff163aa11c7152c612365df0552bde330cf9a6d1195f428a38726300578b98a` |
| `p2-optional-cooperativity` | `p2-optional-cooperativity` | `5a874794acfb42c8e3ca86f93a6b009970b31c5a15745317ff0bd1433016b701` | `874e589364b67750bf34b0e8d67315ae47e11794743f6921e977249e6070fe09` |
| `p2-optional-periodic-orbit` | `p2-optional-orbit` | `a5a11533711b132d1542007c11d837a401bfe5b9cd1dc43f6c9e8b4b14cfd2e6` | `e537457e0a3c2cb71644c09bb4915bb481f4ae92476e2bce55e1d576190cf999` |
