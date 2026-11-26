# Mathematical audit

## Assumptions and dimensions

Let there be (n) gene nodes. Gene indices are (i,j); (p) is the perturbed gene; (c) and (s) are target and source cellular contexts; (f) is a program family; (m) indexes programs within a family; and (K) is propagation depth. The intervention strength satisfies (0\le\kappa\le1), the mixing coefficient satisfies (0\le\beta\le1), and (gamma\ge0).

- (e_p,u_{p,\kappa},h^{(k)}\in\mathbb R^n).
- (P_c\in\mathbb R^{n\times n}), with row (j), column (i) carrying the edge (i\to j).
- (B_f\in\mathbb R^{M_f\times n}), where (M_f) is the number of programs in family (f).
- (lambda_f\in\mathbb R_{>0}); (B_fh^{(K)}\in\mathbb R^{M_f}).
- (y_{p,c},\hat y_{p,c}\in\mathbb R^{M}), (M=\sum_fM_f), after concatenating families.

The signed edge weight is

\[
w_{ij,c}=s_{ij}m_{ij,c}a_{ij,c},
\qquad s_{ij}\in\{-1,+1\},\quad m_{ij,c}\ge0,
\]

and

\[
d_j^-=\max\!\left(1,\sum_i1[(i,j)\in E]\right),\qquad
P_{c,ji}=w_{ij,c}/d_j^-.
\]

This orientation is correct: ((P_ch)_j=\sum_iw_{ij,c}h_i/d_j^-) aggregates incoming sources (i) into target (j).

Define the replacement clamp

\[
\mathcal C_{p,\kappa}(z)=C_pz+u_{p,\kappa},\qquad
C_p=I-e_pe_p^\top,\qquad u_{p,\kappa}=-\kappa e_p.
\]

The exact P0 recurrence is

\[
h^{(0)}=u_{p,\kappa},
\]
\[
\tilde h^{(k+1)}=(1-\beta)h^{(k)}+\beta\tanh(\gamma P_ch^{(k)}),
\]
\[
h^{(k+1)}=\mathcal C_{p,\kappa}(\tilde h^{(k+1)}).
\]

The hyperbolic tangent is coordinatewise.

## 1. Sign preservation of mechanistic edges

The gate is (a_{ij,c}=2\sigma(f_\theta(r_{ijc}))), hence (0<a_{ij,c}<2). If (m_{ij,c}>0), then (m_{ij,c}a_{ij,c}>0), so

\[
\operatorname{sign}(w_{ij,c})=\operatorname{sign}(s_{ij})=s_{ij}.
\]

If (m_{ij,c}=0), the edge weight is zero and no sign is asserted. Thus training can attenuate or amplify a supported relation but cannot reverse its curated sign. This does not prove that the curated sign is biologically correct in every context.

## 2. Identity initialization of the gate

Initialize every affine weight and bias in the shared gate MLP so that its scalar output logit is zero. Then

\[
a_{ij,c}=2\sigma(0)=1.
\]

Therefore the learned model begins at the evidence-weighted graph rather than a randomly rescaled graph. The scalar regularizer

\[
L_{gate}=\operatorname{mean}_{(i,j),c}\left[(a_{ij,c}-1)^2\right]
\]

is nonnegative and is zero at identity; the default coefficient is (lambda_{gate}=0.01).

## 3. Boundedness of scalar propagation

Assume (h^{(k)}\in[-1,1]^n). Because (	anh(z)\in[-1,1]) for every real (z), both (h^{(k)}) and (	anh(\gamma P_ch^{(k)})) lie in the hypercube. Their convex combination with (0\le\beta\le1) also lies in ([-1,1]^n). The clamp changes only coordinate (p) to (-\kappa\in[-1,0]), so (h^{(k+1)}\in[-1,1]^n). Since (h^{(0)}=-\kappa e_p\in[-1,1]^n), induction proves boundedness for all (k\le K). This is boundedness, not equilibrium convergence.

## 4. Persistence of the CRISPRi target

For any (z),

\[
e_p^\top\mathcal C_{p,\kappa}(z)=e_p^\top C_pz+e_p^\top(-\kappa e_p)=0-\kappa.
\]

Therefore (h_p^{(k)}=-\kappa) for every (k=0,\ldots,K). The perturbation cannot decay through propagation.

## 5. Zero intervention gives zero mechanistic response

Set (kappa=0). Then (h^{(0)}=0). If (h^{(k)}=0), then (P_ch^{(k)}=0), (	anh(0)=0), (	ilde h^{(k+1)}=0), and (mathcal C_{p,0}(0)=0). Hence (h^{(K)}=0) by induction. Because the program readout has no bias,

\[
\hat y_{f,p,c}=\lambda_fB_fh^{(K)}=0.
\]

This guarantee would be broken by an additive propagation or readout bias.

## 6. Positive family calibration cannot reverse signs

With (lambda_f=\exp(\ell_f)>0), each program coordinate obeys

\[
\operatorname{sign}(\lambda_f[B_fh^{(K)}]_m)=\operatorname{sign}([B_fh^{(K)}]_m)
\]

for a nonzero uncalibrated value. Calibration can change magnitude but not direction. There is one scalar per family, no bias, and no target- or context-specific calibration.

## 7. EMP-E2-R2 is a convex combination

For an eligible source context (s), define

\[
w_{s,p,c,m}=Q_{s,p}\frac{\exp(\rho S(c,s))}{\sigma_{s,p,m}^2+\tau_{p,m}^2+\epsilon},
\]

where (Q_{s,p}\in\{0,1\}), (ho\ge0), all variances are nonnegative, and (epsilon>0). Thus (w_{s,p,c,m}\ge0). If at least one source has (Q_{s,p}=1), then (W=\sum_sw_{s,p,c,m}>0) and

\[
\pi_{s,p,c,m}=w_{s,p,c,m}/W\ge0,\qquad \sum_s\pi_{s,p,c,m}=1.
\]

Consequently

\[
\hat y^{EMP}_{p,c,m}=\sum_s\pi_{s,p,c,m}y_{p,s,m}
\]

lies in the convex hull of observed eligible source-context effects for that program coordinate. The no-eligible-source case must be explicit and cannot be silently replaced by zero.

## 8. FUS-F0 is a convex combination

Let the fusion weight (eta\in[0,1]) be selected only within inner folds and then frozen for the outer fold. Define

\[
\hat y^{FUS}_{p,c,m}=\eta\hat y^{EMP}_{p,c,m}+(1-\eta)\hat y^{MECH}_{p,c,m}.
\]

The two coefficients are nonnegative and sum to one; therefore each fused coordinate is a convex combination of the two predictions. P0 does not use an unrestricted target- or context-specific fusion gate.

## Local linear interpretation and the role of K

Near zero, (	anh(z)\approx z). Let

\[
T_c=(1-\beta)I+\beta\gamma P_c,
\qquad A_c=C_pT_c.
\]

Applying the affine clamp gives the local recurrence

\[
h^{(k+1)}\approx A_ch^{(k)}+u,
\qquad u=u_{p,\kappa}.
\]

Starting from (h^{(0)}=u), repeated substitution yields

\[
h^{(K)}\approx A_c^Ku+\sum_{t=0}^{K-1}A_c^tu.
\]

The term (A_c^tu) aggregates locally linear walks of up to (t) propagated steps, modulated by self-retention, edge weights, and target-coordinate removal before reinjection. Thus (K) has a path-length/repeated-intervention interpretation. This derivation is a local linearization of the exact tanh dynamics. It is not a claim that P0 converges to an equilibrium, nor that graph walks correspond one-to-one to biochemical reaction paths.

## Scalar-loss audit

For a training set (mathcal T), a valid example objective is

\[
L_{data}=\frac{1}{|\mathcal T|}\sum_{(p,c)\in\mathcal T}\sum_f
\frac{1}{M_f}\left\|\hat y_{f,p,c}-y_{f,p,c}\right\|_2^2,
\qquad L=L_{data}+0.01L_{gate}.
\]

Both (L_{data}), (L_{gate}), and (L) are scalars. Family-balanced averaging prevents a large Reactome program count from automatically dominating the other families. A final implementation must define missing-program masks before the family mean.

## Audit conclusions

- The requested guarantees follow from explicit constraints, not empirical fitting.
- Matrix orientation and dimensions are consistent.
- Persistent intervention requires the clamp after every update.
- No convergence claim is justified.
- None of these algebraic properties establishes biological correctness, graph completeness, or predictive improvement.

