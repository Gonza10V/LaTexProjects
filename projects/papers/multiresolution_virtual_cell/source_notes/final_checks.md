# Final quality checks

Checked against the Markdown sources on 2026-09-30.

| Check | Result | Evidence / qualification |
|---|---|---|
| Every symbol defined at first use | Pass by manual audit | Main notation is introduced in §§3–5 and consolidated in Appendix A. |
| No symbol has two meanings | Pass | `i,j,p,c,s,f,m,K,β,ρ` are reserved; `g` is not used as a mathematical index. |
| Node type versus program family | Pass | Explicit distinction in §3. |
| Source `s` versus target `c` | Pass | Definitions and EMP equation use separate symbols. |
| Target `p` versus gene indices `i,j` | Pass | Appendix A and P0 reduction. |
| Mechanistic `β` versus empirical `ρ` | Pass | Separate definitions in §§4–5 and Appendix A. |
| Matrix dimensions | Pass | `math_audit.md` lists dimensions and the loss audit. |
| Orientation of `P_{c,ji}` | Pass | Row `j`, column `i`; incoming source `i→j`. |
| All losses scalar | Pass | Family-balanced scalar data loss plus scalar gate penalty. |
| Persistent intervention | Pass | Replacement clamp follows every propagation update. |
| Held-out perturbational context excluded from preprocessing | Pass as written protocol; implementation pending | §5.6 lists forbidden uses; executable audit remains future work. |
| Literature claims checked against primary/official sources | Pass for cited claims | DOI metadata and primary pages; official Arc page for 2025 wrap-up. |
| Planned versus implemented | Pass | Repository prototype, missing resources, and unimplemented P0 model are explicit. |
| Fabricated experimental results | Pass | No P0 values or performance claims appear. |
| Comparison rows semantically matched | Pass | Prior-work and model-ladder columns use common axes; experiment matrix requires matched target/family/fold. |
| Required limitations | Pass | §9 includes all specified limitations. |
| Required figures editable | Pass | Five Mermaid design sources and five native TikZ sources are present. |
| Figure rendering / visual inspection | Pass | All five figures compiled as vectors; all 15 PDF pages were rasterized and visually inspected for clipping and legibility. |
| 8–12 page target | Pass | The compiled main paper occupies 12 pages before appendices; the complete PDF is 15 pages. |
| Tectonic build | Pass | Tectonic 0.17.0 completed the pinned V2 workspace build and the subsequent `--only-cached` validation. |
| PDF integrity | Pass | Ghostscript 9.50 parsed all 15 pages with the `nullpage` device. |
| LaTeX log | Pass with informational notices | No layout, reference, citation, or compilation warnings; two shared-style `unicode-math` command-override notices remain. |

## Automated text checks

- All 16 required literature items have bibliography records.
- Every manuscript citation key has a matching bibliography key.
- The required model labels and equations are present.
- Prohibited phrases appear only in explicit negations or the claim-discipline ledger, not as affirmative results.
