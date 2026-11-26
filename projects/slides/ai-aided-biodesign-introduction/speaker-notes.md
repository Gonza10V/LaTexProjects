# Speaker notes — Engineering biology from sequence to signal

**Presenter:** Dr Gonzalo Andrés Vidal Peña · **Target:** about 10 min · **Format:** eight 16:9 Beamer slides. These notes are the spoken script. The diagrams are conceptual; slide 7 reports published economic estimates, not sensor results.

## 1. Engineering biology from sequence to signal — 0:40

Hello everyone. I'm Gonzalo Vidal, and I've recently joined the University of Bristol as a Lecturer in Engineering Biology. Today I'd like to introduce myself, my research interests, and a programmable RNA biosensor project I'm offering to students.

The question behind my work is: how can we develop the software, mathematical models, and laboratory workflows required to program biological systems more reliably? My goal is to connect what we intend a biological system to do with what it actually does when we build and measure it.

*Transition:* Let me start with where that perspective comes from.

## 2. Who am I? — 1:00

I'm originally from Chile, and my academic path has moved across biochemistry, computer science, and synthetic biology. I completed my PhD in Computer Science at Newcastle University, where I worked on automating workflows for engineering genetic networks. I then continued this research at the University of Colorado Boulder, developing scientific software, data standards, and connected experimental workflows.

I've now joined Bristol, where I'm establishing DRAGGON Lab: Developing, Researching, and Architecting Genetic and GenOmic Networks. The common thread is that I want biological researchers to specify designs, simulate their behaviour, translate them into experiments, and reuse the resulting knowledge. I build bridges between a biological question, a computational model, and an executable experiment.

*Transition:* That brings me to what I mean by engineering biology.

## 3. My research: Programming living systems — 1:40

My view of engineering biology begins with treating DNA as an engineerable information substrate. But DNA sequence alone is not enough to specify what a living system will do: the genetic network, the host, the environment, and the experimental context all matter.

I organise DRAGGON Lab's work around five connected research areas. The base of this triangle is **Biological Software Foundations**: standards, metadata, repositories, and tools that make designs and measurements machine-readable and reusable. Without that foundation, experiments and models are difficult to connect.

Across the middle are three complementary capabilities. **Autonomous Laboratories** aim to make experimental workflows more systematic and eventually adaptive. **AI-Aided Biodesign** combines biochemical understanding with machine learning to improve prediction and propose designs. **Digital Twins of Living Systems** let us explore how engineered networks behave in cells, microbial communities, hosts, and environments.

At the apex are **Intelligent Genetic & Genomic Networks**: biological systems designed to sense conditions, process information, and respond. The triangle is a research architecture, not a claim that all five areas form an already deployed system.

*Transition:* To understand the project, first consider how its RNA sensor works.

## 4. How does an RNA toehold switch work? — 0:45

In the left panel, the switch RNA folds into a hairpin that hides its ribosome-binding site, so the ribosome cannot readily initiate translation. In the right panel, a complementary trigger RNA binds the exposed toehold sequence and opens the hairpin by strand displacement. This exposes the ribosome-binding site and allows a protein to be made. The illustration is Figure 1 from Ausländer and Fussenegger, *Nature* 516, 333–334 (2014), doi:10.1038/516333a.

*Transition:* Our student project uses this mechanism to turn recognition of a chosen RNA sequence into a measurable fluorescent signal.

## 5. Sequence-to-Signal: RNA biosensors — 1:30

The project I offer in SEMTM0003 is **Sequence-to-Signal: Design, Build, Test and Learn of Programmable RNA Biosensors**. Students choose a safe viral sequence of 125–500 bp with the professor's approval, then engineer genetic circuits to recognise a non-infectious synthetic RNA derived from it. A section of Potato virus Y, an agriculturally important pathogen, is one example; the exact target can adapt to the students. The classroom experiment expresses designed RNA in laboratory *E. coli*; it does not use infectious virus or directly test infected samples.

The supplied schematic on the left shows the core mechanism: a target RNA and a toehold RNA converge on a reporter output. Students design one longer RNA from their approved target sequence, with three distinct recognition regions. Each region is paired with a different RNA toehold switch. When matching target RNA binds, the switch exposes its ribosome-binding site, enabling translation of a fluorescent reporter: sfGFP or mScarlet. We can then follow reporter production over time.

The two cassettes at the bottom matter: an inducible cassette produces the long RNA trigger, while a separately controlled T7 sensor cassette produces the toehold-regulated reporter. This arrangement lets students vary the input and compare how sequence location and RNA structure affect recognition.

*Transition:* The four-week workflow connects that design to several layers of evidence.

## 6. A four-week design–build–test–learn project — 2:00

The planned library has **18 circuits**: three promoter strengths, three switches aimed at different regions of the same approved long RNA, and two reporters. In **design**, students use ViennaRNA, NUPACK, IntaRNA and Toehold-VISTA to study predicted structure and target accessibility. They select three recognition sites and model how those choices may affect the sensor.

In **build**, students assemble the circuits using a standard method such as MoClo or Loop assembly. Oxford Nanopore whole-plasmid sequencing checks whether each construct matches its intended DNA design. In **test**, a fluorescence plate reader measures response over time under different induction conditions. We can quantify background, activation, dynamic range and kinetics. Selected experiments use RT-qPCR to measure RNA abundance; direct RNA sequencing is conditional on technical feasibility and would help assess transcript integrity and whether each recognition region remains present.

In **learn**, students build an expression model connecting transcription, RNA degradation, toehold regulation, protein translation and fluorophore maturation. They characterise dose-response across induction conditions, compare predictions with RNA measurements and fluorescence kinetics, then propose a second design iteration. Porting the circuit to cell-free expression is optional. Plant-sample detection, sensitivity and specificity validation, and field use are future development stages. The immediate goal is a sequence-verified, quantitatively characterised system that links DNA design to RNA recognition and protein output.

*Transition:* Why might sequence-based sensing be useful beyond this classroom experiment?

## 7. Where programmable RNA sensing could matter — 1:40

The possible applications span agriculture and public health. In crops, Potato virus Y has been estimated to cost the European potato sector about **€187 million per year**, including control costs and lost yield. For a UK-wide example involving several viruses, Defra cites an industry estimate of **£43 million in sugar-beet grower losses during the 2020 virus-yellows outbreak**. Virus yellows comprises beet mild yellowing virus, beet yellows virus and beet chlorosis virus. This is a high-incidence outbreak year, not a normal annual rate or a sum across all UK crops. RNA sensing could eventually support monitoring of sequence-defined plant pathogens, but this project has not tested field samples or shown that its sensors prevent any of these losses.

The approach is not limited to viruses. Bacterial transcripts could also be targets: blackleg and soft rot caused by *Pectobacterium* and *Dickeya* have been estimated to cost the European potato sector about **€46 million per year**. That figure was extrapolated from a Swiss case study and varies among years. A bacterial sensor would need its own design and validation.

The public-health examples show the broader economic stakes of pathogen monitoring. The IMF estimated that global output contracted **3.3% in 2020** during COVID-19. Applying that percentage to the World Bank's 2019 nominal world GDP and converting at the Bank of England's 2020 average dollar-to-sterling rate gives **about £2.3 trillion** as an illustrative scale only, not a measured cash loss or a COVID-only causal estimate. The World Bank projected **US$3.5 billion in Zika-related economic losses in Latin America and the Caribbean in 2016**. CDC, citing a World Bank estimate, reported **US$2.2 billion in 2015 GDP losses for Guinea, Liberia and Sierra Leone** during the Ebola epidemic; other economic shocks also contributed. Those Zika and Ebola figures refer to particular outbreak years, not recurring annual costs. The measures cover different places, periods and mechanisms, so they are context rather than a like-for-like comparison.

The opportunity is adaptable recognition of pathogen sequences. Moving from our internal synthetic-RNA demonstration to crop surveillance or clinical use would require sample preparation, sensitivity and specificity tests, and validation against established methods.

*Transition:* That is the direction I hope to explore with students and collaborators.

## 8. Thank you — 0:30

So that's my introduction and the project I'm offering. My research connects software, data, models and experiments to make biological systems more understandable and programmable.

At Bristol, I'm excited to collaborate across biology, engineering, mathematics, and AI, and to help train students who can work confidently across those boundaries. Thank you. I look forward to meeting and working with you.

## Source and claim notes

- The five research-area names and lab expansion come from [DRAGGON Lab research](https://draggonlab.org/research/) and the [lab homepage](https://draggonlab.org/), accessed 2026-10-18.
- Presenter biography, role, timing, and wording were supplied in the `/Users/gonzalovidal/Downloads/gonzalo_ai_aided_biodesign_6_slide_brief.md`. The brief is the authority for personal details; check them with the presenter before external distribution.
- The toehold mechanism figure on slide 4 is Figure 1 from [Ausländer and Fussenegger, *Nature* 516, 333–334 (2014)](https://doi.org/10.1038/516333a), supplied by the presenter. It illustrates the generic mechanism, not a result from the student project.
- The SEMTM0003 project specification, design factors, methods, prospective outcomes and limitations were supplied by the presenter in this conversation on 2026-10-18. The presenter-supplied `innovationproject.svg` is archived in `sources/images/`; its PNG rendering is embedded on slide 5. Explanatory text beside it describes the planned three recognition regions and two possible reporters, which are not depicted in the original image.
- The DNA motif, research triangle and project figures are conceptual diagrams. They are not measured results or evidence of clinical, agricultural or field performance. The planned library contains 18 circuits; direct RNA sequencing and cell-free work are conditional or optional, and plant-sample detection remains future work.
- Slide 7 places a source directly beneath each economic claim. For Idaho, McIntosh's 2014 model estimates US$19.56 million in direct PVY-associated output impact; an often-quoted US$33.93 million figure includes indirect effects. For the UK, Defra reports the sugar-beet industry's **£43m grower-loss estimate in the exceptional 2020 virus-yellows outbreak**; a separate £24m processor effect is excluded from the slide amount. For the EU, Dupuis and colleagues estimate €187.2 million in annual PVY losses using older area, economic and agronomic inputs. These amounts differ in crop, pathogen, geography, period and cost definition and should not be ranked or compared as a ratio. The 2001 review's older UK £30–50 million potato-virus estimate was removed because the underlying Hull (1984) citation appears unrelated to the economic calculation. An alternative UK extrapolation from Scottish seed-crop certification failures was also excluded because it estimates crop value affected, not yield losses, and assumes an unverified national failure rate. The COVID pound figure is a derived illustration from mismatched real-growth and nominal-GDP measures, not a directly published loss estimate. Full source links, scope, uncertainty and claim-to-evidence mapping are recorded in `sources/documents/impact-evidence.md`. None of the cited economic burdens quantifies benefits that this sensor has achieved or would necessarily deliver.
