# Evidence protocol (set before manuscript experiments)

Question: Which changes in LOICA 2 make biological designs reusable, experimental context explicit, and numerical/export semantics inspectable?

Primary implementation source: local LOICA 2.0.0a1 working tree, based on commit 22fe10ae5e7ef7799bae9a264a19cacef35135ca, with uncommitted changes. Preserve source hashes and a source archive. Historical comparison: published LOICA article and preserved `src/loica/legacy` in the same snapshot. This is a descriptive architecture comparison, not a performance experiment across releases.

Select evidence from implementation, model/delivery/migration documentation, and executable regression tests. Exclude unsupported release claims, biological validation, and inferred external integrations. The public GitHub page may lag the local checkout. Bibliographic selection is targeted (original LOICA article and official interchange specifications), not a systematic review.

Numerical probes use float64, seconds, litres, counts per representative cell internally, and total extracellular counts. All parameters are illustrative and unfitted. Fix protocols before examining values:

1. Production/decay: one DNA copy, production 5 molecules/cell/s, degradation 0.1/s, initial protein 10 molecules/cell; 201 observations from 0 to 100 s. Compare RK45 and BDF with the exact solution at rtol 1e-5, 1e-7, 1e-9 and atol = rtol/100. Report maximum absolute count error and error/50. Finest error must be below 1e-5 counts; coarse-to-fine improvement is checked without assuming strict monotonicity.
2. Closed passive transport: 1000 non-growing cells, cell volume 1e-15 L, medium volume 1e-11 L, permeability 0.1/s; initially 100 molecules/cell and zero extracellular molecules. Sample 201 times over 0–100 s. Compare both solvers with exact intracellular relaxation and test total N*x+e = 100000 molecules (relative residual <1e-7). Use rtol 1e-9, atol 1e-11. No sinks, feed, degradation, or reactions.
3. Reuse: two samples share a strain but initialize protein at 10 or 80 counts/cell. Check repeated execution leaves default counts and sample initial states unchanged, and native JSON round-trip preserves compiled digest.
4. Export: run the same production/decay model through exported SBML using RoadRunner (rtol 1e-10, atol 1e-12); compare with the analytic solution and LOICA BDF on the same grid; target max error <1e-5 counts. Keep the XML and provenance.
5. Case study: use the source's distributed three-strain ring with connected and interrupted secretion conditions, at 401 observations over 0–2000 s. Compare RK45 and BDF at rtol 1e-8, atol 1e-10; report max difference divided by max(1, max absolute RK45 signal), separately for each sample. This is a numerical demonstration, not evidence of synchronization, sustained oscillation or improved biological prediction.

Regression selection: test_v2.py, test_contract_edges.py, test_standards_v2.py, test_clients_v2.py, test_review_fixes.py. No core code changes are authorized by or needed for this document task. Record the executed selection and all failures/skips. Tests cannot establish biological validity.

Falsifiers: altered definition state after runs, violated closed-system conservation, solver error above the declared bound, loss of digest under native round-trip, or export disagreement would invalidate the corresponding implementation claim. Report failures rather than adjusting thresholds after observing results.
