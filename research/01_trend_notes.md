# AI-assisted formal verification of software: landscape notes as of 2026-12-16

Background for a short review of Meta's "Code Proof For Everybody" (blog, December 14, 2026, https://research.meta.ai/blog/code-proof-for-everybody). The blog is by Meta Superintelligence Labs. Its authors are Peter O'Hearn, Sacha-Élie Ayoun, Shuchao Bi, Maya Bechler-Speicher, Ákos Hajdu, Mark Harman, Pascal Kesseli, Yong Lin, David Pichardie, Azalea Raad, Robert Rusch, Opale Sjöstedt, Martin Trojer and Zheng Zhao. The post introduces Leanified Hoare Logic (LHL), the Cert, Flight and Breeze methods, and the `code-proof` agent skill (https://github.com/facebookresearch/code-proof). The technical report, arXiv 2612.19763, is read separately and is not summarized here. This note covers only the surrounding landscape.

How this note was made and how to read it:
- Compiled on 2026-12-16. Every web page, arXiv record and repository was read on that day unless an item says otherwise. GitHub figures come from read-only `gh api` calls and are snapshots; Section E gives the times in UTC.
- Text in quotation marks is copied from the cited page. A page read through a summarizing fetch rather than as full text is marked "(via fetch summary)". PDFs (MIT xv6 paper, DeepMind Signal report, Anthropic appendix) were converted to text and read directly.
- Dates are first public posting (arXiv v1) unless stated. "UNVERIFIED" marks anything that could not be confirmed from a primary source. Company figures are the companies' own claims unless another source is named.
- Numbers in different rows are often not comparable. They differ in sampling budget (pass@k), cost basis, corrected or original problem statements, and which part of a task counts as success.
- Model names (Opus 5.5, Fable, Gemini 4 Carbon, GPT-5.6, GPT-6.3 Astra and so on) are given as the sources give them.

Contents:
- A. Foundations
- B. LLMs and proof assistants for mathematics
- C. LLMs for program verification (core)
- D. Industry and lab announcements, 2025–2026
- E. Agent Skills as a distribution format, and uptake
- F. Open debates
- Timeline


## A. Foundations

Bibliographic data below was checked against Crossref metadata (api.crossref.org) unless stated otherwise; the DOI link is the publisher landing page.

#### A.1 Floyd, "Assigning meanings to programs" — 1967
- Source: https://doi.org/10.1090/psapm/019/0235771 (metadata: https://api.crossref.org/works/10.1090/psapm/019/0235771)
- Bibliographic: Robert W. Floyd; Proceedings of Symposia in Applied Mathematics, vol. 19 ("Mathematical Aspects of Computer Science"), American Mathematical Society, 1967, pp. 19–32; DOI 10.1090/psapm/019/0235771.
- What: Inductive-assertion method for flowchart programs: assertions attached to program points, with a verification condition per command.
- Status: verified from primary (Crossref). Volume 19 is taken from the DOI path; the Crossref record has no separate volume field.

#### A.2 Hoare, "An axiomatic basis for computer programming" — October 1969
- Source: https://doi.org/10.1145/363235.363259
- Bibliographic: C. A. R. Hoare; Communications of the ACM 12(10):576–580, October 1969; DOI 10.1145/363235.363259.
- What: Axioms and rules of inference for proving partial correctness of programs (assignment axiom, rules of consequence, composition, iteration). The original paper writes the triple as P {Q} R (precondition, program, postcondition).
- Status: bibliographic data verified (Crossref). The "P {Q} R" notation detail is from the standard literature; the ACM full text returned HTTP 403 and was not re-checked (UNVERIFIED for that detail only).

#### A.3 Dijkstra, weakest preconditions — August 1975 (book 1976)
- Source: https://doi.org/10.1145/360933.360975
- Bibliographic: Edsger W. Dijkstra, "Guarded commands, nondeterminacy and formal derivation of programs"; Communications of the ACM 18(8):453–457, August 1975; DOI 10.1145/360933.360975. Book: E. W. Dijkstra, *A Discipline of Programming*, 1976 (Open Library work OL4780088W, https://openlibrary.org/works/OL4780088W; publisher Prentice-Hall per standard citation, not shown in that record).
- What: Guarded-command language and the weakest-precondition predicate transformer wp(S, R), used to derive programs together with their correctness arguments.
- Status: article verified (Crossref); book year verified (Open Library); publisher UNVERIFIED in a primary record.

#### A.4 Separation logic — O'Hearn, Reynolds and Yang (CSL 2001); Reynolds (LICS 2002)
- Source: https://doi.org/10.1007/3-540-44802-0_1 ; https://doi.org/10.1109/LICS.2002.1029817 ; LICS 2002 programme page https://lics.siglog.org/2002/Reynolds-ALogicforSharedMuta.html
- Bibliographic: (1) Peter O'Hearn, John Reynolds, Hongseok Yang, "Local Reasoning about Programs that Alter Data Structures", in L. Fribourg (ed.), Computer Science Logic, 15th International Workshop, CSL 2001, 10th Annual Conference of the EACSL, Paris, France, September 10–13, 2001, LNCS vol. 2142, Springer, 2001, pp. 1–19; DOI 10.1007/3-540-44802-0_1. (2) John C. Reynolds, "Separation logic: a logic for shared mutable data structures", Proceedings 17th Annual IEEE Symposium on Logic in Computer Science (LICS 2002), Copenhagen, July 22–25, 2002, IEEE Computer Society, pp. 55–74; DOI 10.1109/LICS.2002.1029817.
- What: Extension of Hoare logic with the separating conjunction (P * Q) and the frame rule, so that a proof about one part of the heap stays valid when other, disjoint parts exist ("local reasoning").
- Status: verified (Crossref for both; LNCS volume 2142 confirmed by Oxford's publication record https://www.cs.ox.ac.uk/publications/publication4941-abstract.html because the Crossref record omits it). Conference dates of LICS 2002 come from the LICS site, not from Crossref (Crossref has no issue date).

#### A.5 CompCert — Leroy, POPL 2006 and CACM 2009
- Source: https://doi.org/10.1145/1538788.1538814 ; https://doi.org/10.1145/1111037.1111042
- Bibliographic: Xavier Leroy, "Formal verification of a realistic compiler", Communications of the ACM 52(7):107–115, July 2009; DOI 10.1145/1538788.1538814. Earlier: Xavier Leroy, "Formal certification of a compiler back-end or: programming a compiler with a proof assistant", POPL 2006 (33rd ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages), pp. 42–54, 2006-01-11; DOI 10.1145/1111037.1111042.
- What: A C compiler (CompCert) programmed and proved semantics-preserving in the Coq (now Rocq) proof assistant. (Context: Meta's cert lane builds on a Lean port of CompCert 3.17's `Csem`, per the code-proof README in vendor/.)
- Status: verified (Crossref).

#### A.6 seL4 — Klein et al., SOSP 2009
- Source: https://doi.org/10.1145/1629575.1629596
- Bibliographic: Gerwin Klein, Kevin Elphinstone, Gernot Heiser, June Andronick, David Cock, Philip Derrin, Dhammika Elkaduwe, Kai Engelhardt, Rafal Kolanski, Michael Norrish, Thomas Sewell, Harvey Tuch, Simon Winwood, "seL4: formal verification of an OS kernel", Proceedings of the ACM SIGOPS 22nd Symposium on Operating Systems Principles (SOSP '09), pp. 207–220, 2009-10-11; DOI 10.1145/1629575.1629596.
- What: Machine-checked (Isabelle/HOL) functional-correctness proof of the seL4 microkernel's C implementation against an abstract specification.
- Status: verified (Crossref). (How 2026 sources quote seL4's effort, and where they disagree, is in F.3; D.3 has DeepMind's figures.)

#### A.7 Iris and VST (concurrent / foundational separation logics)
- Source: https://doi.org/10.1145/2676726.2676980 ; https://doi.org/10.1017/S0956796818000151 ; https://doi.org/10.1007/978-3-642-19718-5_1 ; https://doi.org/10.1017/CBO9781107256552 ; https://doi.org/10.1007/s10817-018-9457-5
- Bibliographic:
  - Ralf Jung, David Swasey, Filip Sieczkowski, Kasper Svendsen, Aaron Turon, Lars Birkedal, Derek Dreyer, "Iris: Monoids and Invariants as an Orthogonal Basis for Concurrent Reasoning", POPL 2015 (42nd ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages), pp. 637–650, 2015-01-14; DOI 10.1145/2676726.2676980.
  - Ralf Jung, Robbert Krebbers, Jacques-Henri Jourdan, Aleš Bizjak, Lars Birkedal, Derek Dreyer, "Iris from the ground up: A modular foundation for higher-order concurrent separation logic", Journal of Functional Programming 28, e20, 2018 (online 2018-11-22); DOI 10.1017/S0956796818000151.
  - Andrew W. Appel, "Verified Software Toolchain" (invited talk), ESOP 2011, Programming Languages and Systems, LNCS, Springer, 2011, pp. 1–17; DOI 10.1007/978-3-642-19718-5_1.
  - Andrew W. Appel, Robert Dockins, Aquinas Hobor, Lennart Beringer, Josiah Dodds, Gordon Stewart, Sandrine Blazy, Xavier Leroy, *Program Logics for Certified Compilers*, Cambridge University Press, 2014 (issued 2014-04-21); DOI 10.1017/CBO9781107256552.
  - Qinxiang Cao, Lennart Beringer, Samuel Gruetter, Josiah Dodds, Andrew W. Appel, "VST-Floyd: A Separation Logic Tool to Verify Correctness of C Programs", Journal of Automated Reasoning 61(1–4):367–422, 2018 (2018-02-21); DOI 10.1007/s10817-018-9457-5.
- What: Iris is a higher-order concurrent separation logic framework mechanized in Coq/Rocq; VST is a separation logic for CompCert C, proved sound in Coq/Rocq, with VST-Floyd as its proof-automation layer. Both reappear in 2026 AI work: MachCSL (Kaashoek & Zeldovich, Section D) builds on Iris; GenProof's QuickProof (Section D) targets VST.
- Status: verified (Crossref for all five).

#### A.8 Retrospectives on Hoare logic
- Source: https://doi.org/10.1145/1562764.1562779 ; https://doi.org/10.1007/s00165-019-00501-3
- Bibliographic: C. A. R. Hoare, "Viewpoint: Retrospective: an axiomatic basis for computer programming", Communications of the ACM 52(10):30–32, October 2009; DOI 10.1145/1562764.1562779. Krzysztof R. Apt and Ernst-Rüdiger Olderog, "Fifty years of Hoare's logic", Formal Aspects of Computing 31(6):751–807, December 2019; DOI 10.1007/s00165-019-00501-3.
- What: Hoare's own 40-year look back (2009) and a 57-page survey of the logic's development over 50 years (2019).
- Status: verified (Crossref).

#### A.9 Death of Sir Tony Hoare — 5 March 2026
- Source: Wolfson College, Oxford (2026-03-16) https://www.wolfson.ox.ac.uk/news/wolfson-emeritus-fellow-professor-sir-tony-hoare-dies/ ; Merton College, Oxford (2026-05-27) https://www.merton.ox.ac.uk/news/professor-sir-charles-anthony-richard-tony-hoare-1934-2026 ; Computer History Museum, Dag Spicer (2026-03-11) https://computerhistory.org/blog/in-memoriam-sir-antony-hoare-1934-2026/ ; University of Cambridge Reporter No 6819 (2026-03-18) https://rso.admin.cam.ac.uk/reporter/2025-26/weekly/6819/section3.shtml ; Oxford Department of Computer Science news (2026-03-12) https://www.cs.ox.ac.uk/news/2516-full.html ; BCS, Martin Cooper (2026-03-18) https://www.bcs.org/articles-opinion-and-research/celebrating-the-life-of-car-tony-hoare/
- What: Sir Charles Antony Richard (Tony) Hoare died on 5 March 2026, aged 92, at home. Born 11 January 1934 in Colombo (BCS; CHM gives "Born in Colombo, Sri Lanka").
- Key quotes: Wolfson: "who died peacefully at home on 5 March 2026 at the age of 92, surrounded by his family." Merton: "died peacefully at home on 5 March 2026." CHM: "who died on March 5, 2026, at the age of 92." Cambridge Reporter: "died on 5 March 2026, aged 92 years" (notice lists him as "Honorary Fellow of Darwin College"). BCS: "Tony Hoare was born on 11 January 1934 in Colombo".
- Status: date and age verified from several primary institutional sources that agree. City of death: UNVERIFIED — the institutional notices say only "at home"; Wikipedia (secondary) gives Cambridge, England. Note: the IEEE Computer Society history page https://history.computer.org/hoare.html was reported by search as giving a 2022 death date; that conflicts with all institutional sources and should not be used. The README's spelling "Charles Antony Richard" matches the Cambridge Reporter and BCS; Merton's headline spells "Anthony".

## B. LLMs and proof assistants for mathematics

Milestones only. Compute budgets (pass@k, dollars, GPU-days) differ by orders of magnitude between rows, so numbers are not directly comparable. PutnamBench's Lean problem count grew over time (640 at release; 657/658/660 in 2025 papers; 672 on the leaderboard in Dec 2026).

#### B.0 Benchmarks used below: miniF2F (2021), PutnamBench (2024), and a miniF2F audit (2025)
- Source: https://arxiv.org/abs/2109.00110 ; https://arxiv.org/abs/2407.11214 ; https://arxiv.org/abs/2511.03108 ; leaderboard https://trishullab.github.io/PutnamBench/leaderboard.html (data: https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)
- Bibliographic: Kunhao Zheng, Jesse Michael Han, Stanislas Polu, "MiniF2F: a cross-system benchmark for formal Olympiad-level mathematics", arXiv 2109.00110 (2021-08-31), ICLR 2022. George Tsoukalas, Jasper Lee, John Jennings, Jimmy Xin, Michelle Ding, Michael Jennings, Amitayush Thakur, Swarat Chaudhuri, "PutnamBench: Evaluating Neural Theorem-Provers on the Putnam Mathematical Competition", arXiv 2407.11214 (2024-07-15), NeurIPS 2024 Datasets & Benchmarks. Azim Ospanov, Farzan Farnia, Roozbeh Yousefzadeh, "miniF2F-Lean Revisited: Reviewing Limitations and Charting a Path Forward", arXiv 2511.03108 (2025-11-05).
- What: miniF2F = olympiad-style statements (AIME, AMC, IMO) formalized for several systems; PutnamBench = Putnam competition problems formalized in Lean 4, Isabelle and Coq/Rocq. The 2025 audit found many miniF2F formal statements disagree with their informal versions and released a corrected miniF2F-v2.
- Key numbers: miniF2F: "consists of 488 problem statements drawn from the AIME, AMC, and the International Mathematical Olympiad (IMO)". PutnamBench: "PutnamBench consists of 1692 hand-constructed formalizations of 640 theorems". Leaderboard (Dec 2026): "Lean — all 672 solved (cheapest first)"; "346 of the 672 problems contain an answer placeholder that the prover must infer"; "Isabelle (out of 640)"; "Rocq (out of 412)". Audit: "discrepancies between the formal and informal statements for more than half of the problems in miniF2F"; "Evaluating the full theorem proving pipeline on miniF2F-v2 leads to the best accuracy of 70%, a significant improvement from the 40% on the original miniF2F."
- Status: verified from primary (arXiv abstracts; leaderboard HTML and results.json read via the GitHub API on 2026-12-16; last results commit 2026-12-08).

#### B.1 LeanDojo / ReProver — 2023-06-27 (NeurIPS 2023 Datasets & Benchmarks, oral)
- Source: https://arxiv.org/abs/2306.15626
- Bibliographic: Kaiyu Yang, Aidan M. Swope, Alex Gu, Rahul Chalamala, Peiyang Song, Shixing Yu, Saad Godil, Ryan Prenger, Anima Anandkumar; arXiv 2306.15626; "Accepted to NeurIPS 2023 (Datasets and Benchmarks Track) as an oral presentation."
- What: Open toolkit for extracting data from and interacting with Lean, plus ReProver, a retrieval-augmented tactic generator that selects premises from Mathlib.
- Key numbers: "a new benchmark consisting of 98,734 theorems and proofs extracted from Lean's math library"; "It is inexpensive and needs only one GPU week of training." Table 2 (Pass@1, LeanDojo Benchmark): ReProver 51.2 (random split) / 26.3 (novel_premises); without retrieval 47.6 / 23.2; GPT-4 29.0 / 7.4; tidy 23.8 / 5.3. "Our prover discovers 33 proofs in MiniF2F and 39 proofs in ProofNet that currently do not have Lean proofs."
- Status: verified from primary (arXiv abstract; Table 2 via ar5iv HTML).

#### B.2 DeepSeek-Prover (V1) — 2024-05-23
- Source: https://arxiv.org/abs/2405.14333
- Bibliographic: Huajian Xin, Daya Guo, Zhihong Shao, Zhizhou Ren, Qihao Zhu, Bo Liu, Chong Ruan, Wenda Li, Xiaodan Liang, "DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data", arXiv 2405.14333 (venue not stated on the arXiv page).
- What: DeepSeekMath 7B fine-tuned on large-scale synthetic Lean 4 data produced by autoformalizing competition problems and filtering by proof search.
- Key numbers: "8 million formal statements with proofs"; "whole-proof generation accuracies of 46.3% with 64 samples and 52% cumulatively on the Lean 4 miniF2F test, surpassing the baseline GPT-4 at 23.0% with 64 samples"; "successfully proved 5 out of 148 problems in the Lean 4 Formalized International Mathematical Olympiad (FIMO) benchmark, while GPT-4 failed to prove any."
- Status: verified from primary.

#### B.3 AlphaProof + AlphaGeometry 2 at IMO 2024 (silver standard) — 2024-07-25
- Source: https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/
- Bibliographic: Google DeepMind blog, "AI achieves silver-medal standard solving International Mathematical Olympiad problems", July 25, 2024.
- What: AlphaProof (RL-trained prover in Lean) solved the two algebra problems and the number-theory problem; AlphaGeometry 2 solved the geometry problem; the two combinatorics problems were unsolved. Problems were manually translated into formal language.
- Key numbers: "a final score of 28 points" (of 42); "Our systems solved one problem within minutes and took up to three days to solve the others."; "We trained AlphaProof for the IMO by proving or disproving millions of problems".
- Status: verified from primary.

#### B.4 DeepSeek-Prover-V1.5 — 2024-08-15
- Source: https://arxiv.org/abs/2408.08152
- Bibliographic: Huajian Xin, Z.Z. Ren, Junxiao Song, Zhihong Shao, et al. (17 authors), "DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search", arXiv 2408.08152 (no venue on arXiv page; ICLR 2025 per common citation — UNVERIFIED).
- What: Adds RL from proof-assistant feedback and a Monte-Carlo tree search variant (RMaxTS) over proof states.
- Key numbers: "new state-of-the-art results on the test set of the high school level miniF2F benchmark (63.5%) and the undergraduate level ProofNet benchmark (25.3%)." (Sampling budget for these numbers is given in the paper's tables, not in the abstract.)
- Status: verified from primary except the venue.

#### B.5 Kimina-Prover Preview — 2025-04-15
- Source: https://arxiv.org/abs/2504.11354
- Bibliographic: Haiming Wang and 39 others (Kimi/Moonshot AI and Numina, per project; affiliations not shown on the arXiv page), "Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning", arXiv 2504.11354.
- What: 72B "formal reasoning model" trained with large-scale RL from Qwen2.5-72B; distilled 1.5B and 7B models released.
- Key numbers: "Kimina-Prover sets a new state-of-the-art on the miniF2F benchmark, reaching 80.7% with pass@8192."
- Status: verified from primary (affiliation UNVERIFIED).

#### B.6 DeepSeek-Prover-V2 — 2025-04-30
- Source: https://arxiv.org/abs/2504.21801
- Bibliographic: Z.Z. Ren, Zhihong Shao, Junxiao Song, Huajian Xin, et al. (18 authors), "DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition", arXiv 2504.21801.
- What: 671B prover; DeepSeek-V3 decomposes problems into subgoals whose proofs are synthesized into cold-start data for RL.
- Key numbers: "reaching 88.9% pass ratio on the MiniF2F-test" — paper text: "82.4% accuracy with Pass@32, improving to 88.9% with Pass@8192"; "solving 49 out of 658 problems from PutnamBench" — "using a sample budget of 1024 per problem"; ProverBench, "a collection of 325 formalized problems"; "Further evaluation on these 15 AIME problems shows that the model successfully solves 6 of them." (The PutnamBench leaderboard records 47 problems for this model at pass@1024.)
- Status: verified from primary.

#### B.7 IMO 2025 — first formal gold-level claims (July 2025)
- Source: ByteDance Seed (2025-07-23) https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025 ; Seed-Prover paper https://arxiv.org/abs/2507.23726 ; Harmonic (2025-07-28) https://www.harmonic.fun/news/imo-ios/ ; Aristotle paper https://arxiv.org/abs/2510.01346 ; repo https://github.com/ByteDance-Seed/Seed-Prover ; informal context: https://deepmind.google/discover/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad
- Bibliographic: Luoxin Chen et al. (36 authors), "Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving", arXiv 2507.23726 (v1 2025-07-31, v2 2025-08-01). Tudor Achim, Alex Best, Alberto Bietti and 20 others, "Aristotle: IMO-level Automated Theorem Proving", arXiv 2510.01346 (v1 2025-10-01).
- What: Two systems produced Lean proofs for IMO 2025 problems. Seed-Prover (ByteDance): IMO-certified silver score in the competition setting, later five full proofs. Aristotle (Harmonic): Lean proofs for five of six problems, with problem statements formalized by hand. For comparison, Gemini Deep Think's gold (35/42) was in natural language, not Lean.
- Key numbers: Seed: "IMO-certified score of 30 points, equivalent to a silver medal performance" "(scores per problem: 2/7/7/7/7/0)"; "fully solved 4 out of 6 problems and partially solved 1" over three days; "The final score of Seed Prover in IMO 2025 disclosed in this article has been confirmed with the IMO Committee before its release." Paper abstract: "fully prove 5 out of 6 problems"; "Seed-Prover proves 78.1% of formalized past IMO problems, saturates MiniF2F, and achieves over 50% on PutnamBench". Repo: P3 "Solved in 3 days, with a 2000-line formal proof"; P4 "Solved in 3 days, with a 4000-line formal proof". Aristotle: "achieving gold-medal-equivalent performance on the 2025 International Mathematical Olympiad problems"; "providing correct formal solutions to five out of the six problems"; "For each of the problems, we translated the given informal statement by hand into a formal statement." Gemini Deep Think (informal): "solved five out of the six IMO problems perfectly, earning 35 total points", "within the 4.5-hour competition time limit", "officially graded and certified by IMO coordinators".
- Status: verified from primary. Seed-Prover's exact miniF2F percentage (often quoted as 99.6%) was not confirmed from a primary page here — UNVERIFIED; the abstract says only "saturates MiniF2F". Harmonic's own announcement page does not state the 5/6 count or any IMO certification; the count comes from the arXiv paper.

#### B.8 Goedel-Prover-V2 — 2025-08-05
- Source: https://arxiv.org/abs/2508.03613 ; https://blog.goedel-prover.com/
- Bibliographic: Yong Lin, Shange Tang, et al. (Princeton), "Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction", arXiv 2508.03613.
- What: Open 8B and 32B provers trained with scaffolded data synthesis and Lean-compiler-feedback self-correction.
- Key numbers: "Goedel-Prover-V2-8B, reaches 84.6% pass@32 on MiniF2F and outperforms DeepSeek-Prover-V2-671B under the same metric, despite being 80X smaller"; "Goedel-Prover-V2-32B, achieves 88.1% on MiniF2F at pass@32 in standard mode and 90.4% in self-correction mode"; "solves 86 problems on PutnamBench at pass@184".
- Status: verified from primary.

#### B.9 Math, Inc. "Gauss" — strong Prime Number Theorem formalized (≈2025-09-10/11)
- Source: https://www.math.inc/gauss ; project page https://math-inc.github.io/strongpnt (repo https://github.com/math-inc/strongpnt)
- What: Autoformalization agent completed the Tao–Kontorovich strong PNT challenge in Lean.
- Key numbers: "with Gauss, we have completed the project after three weeks of effort."; "Using Gauss we produced ~25,000 lines of Lean code, comprising over 1,000 theorems and definitions." Project page: "Most statements and proofs were produced by Gauss" with "targeted human scaffolding and review of key lemmas and strategies."
- Status: claims verified from primary; the announcement page is undated — date UNVERIFIED (search results date the Lean Zulip discussion thread to 2025-09-11; thread not opened: https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Math.2C.20Inc.2C.20and.20Gauss.20discussion.html). Later Gauss results (e.g., sphere-packing formalization, reported March 2026) were not checked.

#### B.10 Hilbert — 2025-09-26
- Source: https://arxiv.org/abs/2509.22819 (code: https://github.com/Rose-STL-Lab/ml-hilbert, per the PutnamBench leaderboard)
- Bibliographic: Sumanth Varambally, Thomas Voice, Yanchao Sun, Zhifeng Chen, Rose Yu, Ke Ye, "Hilbert: Recursively Building Formal Proofs with Informal Reasoning", arXiv 2509.22819. Affiliations are not shown on the arXiv page (Apple/UC San Diego per press — UNVERIFIED).
- What: Agentic framework combining a general reasoning LLM, a prover LLM, a verifier and a retriever, recursively decomposing problems into subgoals.
- Key numbers: "achieving 99.2% on miniF2F, 6.6% points above the best publicly available method"; "It solves 462/660 problems (70.0%), outperforming proprietary approaches like SeedProver (50.4%)". Leaderboard budget: "avg pass@1840" (LLM calls per problem "average: 1840, med: 620, min: 1, max: 60893").
- Status: verified from primary (affiliation UNVERIFIED).

#### B.11 AlphaProof in Nature — 2025-11-12
- Source: https://doi.org/10.1038/s41586-025-09833-y (metadata https://api.crossref.org/works/10.1038/s41586-025-09833-y ; abstract https://research.google/pubs/olympiad-level-formal-mathematical-reasoning-with-reinforcement-learning/)
- Bibliographic: Thomas Hubert, Rishi Mehta, Laurent Sartran, Miklós Z. Horváth, Goran Žužić, et al. (39 authors), "Olympiad-level formal mathematical reasoning with reinforcement learning", Nature 651(8106):607–613; published online 2025-11-12; DOI 10.1038/s41586-025-09833-y.
- What: Method paper for AlphaProof: an AlphaZero-style agent that learns to find Lean proofs by RL on auto-formalized problems, with test-time RL on problem variants.
- Key numbers: "by training on millions of auto-formalized problems"; "solved three out of the five non-geometry problems, including the competition's most difficult problem"; "achieved with multi-day computation, resulted in reaching a score equivalent to that of a silver medallist".
- Status: verified from primary (Crossref; Google Research abstract page). nature.com itself redirected to a login and was not read.

#### B.12 Putnam 2025 (exam ended 2025-12-06) — formal results
- Source: https://github.com/AxiomMath/Putnam2025 (Lean Reservoir page https://reservoir.lean-lang.org/@AxiomMath/Putnam2025) ; Seed-Prover 1.5 (B.13)
- What: AxiomProver (Axiom Math) produced Lean 4 proofs for all 12 Putnam 2025 problems, 8 of them by the end of the competition and 4 in the following days. ByteDance reports 11 of 12 with Seed-Prover 1.5.
- Key numbers: AxiomProver README: by the end of the competition it "had solved 8 out of 12 problems"; "Asterisk denotes solutions found after the competition" (A5, A6, B4, B6 starred); built for "Lean 4.21.0". Seed-Prover 1.5: "we solved 11 out of 12 problems from Putnam 2025 within 9 hours."
- Status: verified from primary (self-reported by the developers; no third-party grading found). Axiom's own announcement post was not located — date of the 12/12 claim UNVERIFIED beyond "days after" 2025-12-06.

#### B.13 Seed-Prover 1.5 — 2025-12-19 (blog 2025-12-24)
- Source: https://arxiv.org/abs/2512.17260 ; https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture
- Bibliographic: Jiangjie Chen et al. (22 authors), "Seed-Prover 1.5: Mastering Undergraduate-Level Theorem Proving via Learning from Experience", arXiv 2512.17260.
- What: Agentic Lean prover trained with large-scale agentic RL plus a test-time-scaling workflow.
- Key numbers: "It solves 88% of PutnamBench (undergraduate-level), 80% of Fate-H (graduate-level), and 33% of Fate-X (PhD-level) problems."; blog: IMO 2025 "corresponds to a score of 35/42" (self-assessed, not IMO-certified); blog figure: "computational cost is approximately 0.4 GPU days per problem" (pass@8×8 setting). Leaderboard entry: 581 problems, budget "10 H20 days per problem".
- Status: verified from primary. The two compute figures (0.4 GPU-days vs 10 H20-days) refer to different settings and were not reconciled.

#### B.14 AlphaProof Nexus — 2026-05-21
- Source: https://arxiv.org/abs/2605.22763 (results repo named in the paper: https://www.github.com/google-deepmind/alphaproof-nexus-results)
- Bibliographic: George Tsoukalas et al. (21 authors; mostly Google DeepMind, per the paper's HTML), "Advancing Mathematics Research with AI-Driven Formal Proof Search", arXiv 2605.22763.
- What: Framework "for LLM-aided proof generation" in Lean, applied to open research problems rather than competitions.
- Key numbers: "Our most capable agent autonomously resolved 9 of 353 open Erdős problems at the per-problem cost of a few hundred dollars"; "proved 44/492 OEIS conjectures".
- Status: verified from primary (arXiv abstract and HTML).

#### B.15 Leanstral 1.5 (Mistral AI) — 2026-07-02
- Source: https://mistral.ai/news/leanstral-1-5/
- What: Open-weight (Apache-2.0) Lean prover; claims miniF2F saturation and strong PutnamBench results at low cost.
- Key numbers: "a free Apache-2.0 licensed model with 119B total and only 6B active parameters"; "We saturate miniF2F completely, reaching 100% on both the validation and test sets."; "solves 587/672 PutnamBench problems"; "from 44 problems solved at 50k to 244 at 200k, 493 at 1M, and 587 at 4M" (pass@8, tokens per attempt); "about $4 per problem, against an estimated $300 or more for Seed-Prover"; FATE-H/X "solving 87 and 34 problems respectively". Leaderboard records 588 (Lean v4.22/v4.27 mix), budget "4m tokens per problem".
- Status: verified from primary (self-reported vendor claims).

#### B.16 IMO 2026 (Shanghai, July 15–16, 2026) — AxiomProver formal 42/42 (self-reported)
- Source: https://github.com/AxiomMath/IMO2026
- What: Repository with Lean 4 statements and proofs for all six IMO 2026 problems, both described as autonomously generated by AxiomProver; checked with a verification script and the Comparator tool.
- Key numbers: "AxiomProver solved all six problems, achieving a perfect score of 42/42."; per-problem times listed: Q1 24 min, Q2 360 min, Q3 869 min, Q4 39 min, Q5 65 min, Q6 139 min; "Built against Mathlib `v4.31.0`".
- Status: verified as a primary self-report. No IMO certification found; whether the times fall within the competition window is not stated. No IMO 2026 formal results from Harmonic, ByteDance or Google DeepMind were found (searches 2026-12-16; Harmonic news list has no IMO 2026 item).

#### B.17 PutnamBench (Lean) saturated — Aug–Nov 2026
- Source: leaderboard data https://github.com/trishullab/PutnamBench/blob/main/docs/results.json (rendered at https://trishullab.github.io/PutnamBench/leaderboard.html) ; Logical Intelligence https://logicalintelligence.com/aleph-prover-final.html ; NEAR AI repo https://github.com/SkidanovAlex/putnambench-deepseek ; Astrio https://www.astriolabs.com/index/forall-lean-agent ; Midas https://mi.inc/blog/midas-prover-solves-putnambench ; Ensemble Prover https://github.com/graviterra/ensemble-prover ; Humanfia https://github.com/humanfia/putnambench
- What: Several systems report 672/672 on the Lean track; the leaderboard's featured ranking now orders full solvers by cost. Dates below are leaderboard "date-added", not release dates.
- Key numbers (as recorded in results.json):
  - Aleph Prover (Logical Intelligence): 500 (2025-12-23, "Avg $23, Limit $100 per problem") → 637 (2025-12-26) → 668 (2026-01-11, "Avg $68, Limit $1400 per problem") → 672 (2026-08-26, "Avg $74, Max $1468 per problem"). Vendor page: "Aleph solved all 672/672 problems (100%), completing the benchmark and placing first among all provers."; "The results were submitted to the PutnamBench authors for verification on August 25, 2026."
  - Humanfia: 672 (2026-08-27), "Avg $44.5 total cost/problem", "GPT-5.6 sol with xhigh reasoning in harness".
  - NEAR AI (w/ DeepSeek V4): 672 (2026-09-04), "Mean $0.17, median $0.04, max $11.18 per problem"; "DeepSeek V4 Flash (284B total / 13B active) and V4 Pro (1.6T total / 49B active)"; repo README: "for a total of **$111.85**"; "Two problems were submitted against fixed formalizations".
  - Midas Prover: 672 in no-answer mode (2026-09-12), "Avg $6.17 and 31 min/problem", "Total reported cost: $4,144.29".
  - Forall (Astrio): 672 (2026-09-24), "using Claude Opus 5 at xhigh reasoning"; "Mean $3.52 actor-side cost/problem; median $2.49"; "reviewer and infrastructure costs not reported".
  - Ensemble Prover (Claude Code, Codex, APIs): 672 (2026-11-09), "328 proofs attributed to Claude Code, 264 to Codex, and 80 to direct APIs"; "582.08M input and 89.74M output tokens".
  - Other tracks: Isabelle "Varto" 640/640 (2026-08-01, "Using GPT-5.5. All problems solved. 130 requires formalization fixes.", "avg $8/problem"); Rocq best "Fable 5.1 Max" 8/412 (2026-10-05, "$45/task").
- Status: verified from primary (leaderboard data maintained by the benchmark authors; vendor pages). Several entries were shared privately for checking; e.g., the 658-problem "Mistral Prover" entry is marked "result is not yet independently verified or endorsed". Some full solves relied on corrected formalizations, so "672/672" is not always against identical statements.

#### B.18 Goedel-Prover-V3 — 2026-12 (HF model created 2026-12-03; leaderboard 2026-12-08)
- Source: https://princeton-pli.github.io/Goedel-Prover-V3/ ; model https://huggingface.co/PrincetonPLI/Goedel-Prover-V3 (API: license apache-2.0, base model Qwen/Qwen3.8-27B)
- Bibliographic: Simon Park, Tomas Ortega, Rodrigo Porto, Jui-Hui Chung, Yoonsang Lee, Yikai Wu, Qishuo Yin, Ayush Khaitan, Alex Kontorovich, Sanjeev Arora, Danqi Chen, Liam Fowl, "Goedel-Prover-V3: A Frontier Lean Agent for Research-level Mathematics on a Single GPU"; paper "forthcoming" (no arXiv ID yet; companion mini-Lean-agent paper arXiv 2610.17331 — not checked).
- What: Open-weight 27B Lean agent that "Runs locally on one 80GB GPU."
- Key numbers: PutnamBench 665/672 at pass@4 ("665 @ 4"); FATE-H 95/100 @1; FATE-X 59/100 @1; ArXivLean 0626 17/46 @1. Leaderboard note: "Seven problems remained unsolved after four attempts each"; budget "pass@4, up to 2M generated tokens per attempt". Page: "an open-source 27B model that achieves a new state-of-the-art in formal theorem proving at < 100B scale".
- Status: verified from primary.

#### Best reported numbers (as of 2026-12-16)

| benchmark | system | number | budget | date | source |
|---|---|---|---|---|---|
| miniF2F-test | Leanstral 1.5 (Mistral) | "100% on both the validation and test sets" (self-reported) | not stated with that claim | 2026-07-02 | https://mistral.ai/news/leanstral-1-5/ |
| miniF2F-test | Hilbert | 99.2% | not stated in abstract | 2025-09-26 | https://arxiv.org/abs/2509.22819 |
| miniF2F-test | DeepSeek-Prover-V2-671B | 88.9% | pass@8192 | 2025-04-30 | https://arxiv.org/abs/2504.21801 |
| miniF2F-test (open 32B) | Goedel-Prover-V2-32B | 88.1% / 90.4% (self-correction) | pass@32 | 2025-08-05 | https://arxiv.org/abs/2508.03613 |
| PutnamBench Lean (672) | Aleph Prover (Logical Intelligence), first full solve on leaderboard | 672/672 | avg $74, max $1468 per problem | 2026-08-26 (added) | results.json; https://logicalintelligence.com/aleph-prover-final.html |
| PutnamBench Lean (672) | NEAR AI agent (DeepSeek V4 Flash/Pro, open weights) | 672/672 | mean $0.17/problem, total $111.85 | 2026-09-04 (added) | https://github.com/SkidanovAlex/putnambench-deepseek |
| PutnamBench Lean (672) | Forall (Astrio, Claude Opus 5) | 672/672 | mean $3.52 actor-side/problem | 2026-09-24 (added) | results.json |
| PutnamBench Lean, no-answer (672) | Midas Prover | 672/672 | avg $6.17, 31 min/problem | 2026-09-12 (added) | https://mi.inc/blog/midas-prover-solves-putnambench |
| PutnamBench Lean, single open model | Goedel-Prover-V3 (27B, one GPU) | 665/672 | pass@4, up to 2M tokens/attempt | 2026-12-08 (added) | https://princeton-pli.github.io/Goedel-Prover-V3/ |
| PutnamBench Isabelle (640) | Varto (GPT-5.5) | 640/640 | avg $8/problem | 2026-08-01 (added) | https://varto.ai/blog/putnambench (via results.json) |
| PutnamBench Rocq (412) | Fable 5.1 Max | 8/412 | $45/task | 2026-10-05 (added) | results.json |
| Putnam 2025 exam (12) | AxiomProver | 12/12 (8 by end of exam) | not stated | Dec 2025 | https://github.com/AxiomMath/Putnam2025 |
| IMO 2026 (6) | AxiomProver | "42/42" (self-reported, formal) | 24–869 min per problem | July 2026 | https://github.com/AxiomMath/IMO2026 |
| FATE-X (100, PhD-level) | Goedel-Prover-V3 | 59/100 | pass@1 | 2026-12 | https://princeton-pli.github.io/Goedel-Prover-V3/ |

Caveats: miniF2F is saturated and, per the 2025 audit (B.0), more than half of its formal statements disagree with the informal problems; Lean PutnamBench was solved in full by several systems within Aug–Nov 2026, so the remaining differences are cost, openness and how answers/statements were handled (with-answer vs no-answer mode, corrected formalizations). Leaderboard dates are the dates entries were added.

## C. LLMs for program verification

Scope: LLM systems and benchmarks that generate proofs, annotations, implementations or specifications that a program verifier or proof assistant checks. Dates are first public posting (arXiv v1) unless stated; numbers in quotes are copied from the cited page (arXiv abstract or HTML body, checked 2026-12-16). Company announcements (Anthropic/Theorem, Google DeepMind, Harmonic, MIT xv6, Math Inc, AWS) are in Section D and are only cross-referenced here.

Naming trap: "Verus-Bench" (AutoVerus, 150 tasks) and "VerusBench" (SAFE, 139 files) are different suites.

### C.1 Dafny

#### C.1.1  Clover / CloverBench — 2023-10-26
- Source: https://arxiv.org/abs/2310.17807 ; venue record: https://theory.stanford.edu/~barrett/pubs/SSP+24-abstract.html
- Bibliographic: Chuyue Sun, Ying Sheng, Oded Padon, Clark Barrett; SAIV '24 (First International Symposium on AI Verification), Montreal, July 2024, pp. 134–155; DOI 10.1007/978-3-031-65112-0_7; arXiv 2310.17807 (v4 2024-11-16).
- What: consistency checks among code, docstring and formal annotations (Dafny), used as a filter for LLM-generated code; CloverBench has 60 textbook-level annotated Dafny programs.
- Key numbers: "our consistency checker achieves a promising acceptance rate (up to 87%) for correct instances while maintaining zero tolerance for adversarial incorrect ones (no false positives)"; "Clover also discovered 6 incorrect programs in the existing human-written dataset MBPP-DFY-50"; "we can fully automatically generate 39 of 60 programs from natural language alone" (GPT-4).
- Status: verified from primary.

#### C.1.2  MBPP-DFY ("Towards AI-Assisted Synthesis of Verified Dafny Methods") — 2024-02-01
- Source: https://arxiv.org/abs/2402.00247
- Bibliographic: Md Rakib Hossain Misu, Cristina V. Lopes, Iris Ma, James Noble; Proc. ACM Softw. Eng. (FSE 2024); DOI 10.1145/3643763.
- What: GPT-4 and PaLM-2 prompted to write verified Dafny methods for MBPP problems; released the MBPP-DFY-153 set later reused by Clover, SAFE and others.
- Key numbers: "Using 178 problems from the MBPP dataset"; "GPT-4 was able to generate verified, human-evaluated, Dafny methods for 58% of the problems, however, GPT-4 managed only 19% of the problems with the Contextless prompt, and even fewer (10%) for the Signature prompt"; "153 verified Dafny solutions to MBPP problems, 50 that we wrote manually, and 103 synthesized by GPT-4".
- Status: verified from primary.

#### C.1.3  Laurel / DafnyGym — 2024-05-27
- Source: https://arxiv.org/abs/2405.16792
- Bibliographic: Eric Mugnier, Emmanuel Anaya Gonzalez, Ranjit Jhala, et al.; "accepted at OOPSLA 25" (arXiv comment); v2 title "Laurel: Unblocking Automated Verification with Large Language Models".
- What: LLM generation of helper assertions for Dafny lemmas, placing a placeholder at the verifier-error location and retrieving similar assertions from the same codebase; DafnyGym = lemmas from three real-world Dafny codebases.
- Key numbers: "Laurel is able to generate over 56.6% of the required assertions given only a few attempts".
- Status: verified from primary (venue from arXiv comment).

#### C.1.4  DafnyBench — 2024-06-12 (re-measured 2025-09)
- Source: https://arxiv.org/abs/2406.08467 ; venue: https://neurips.cc/virtual/2024/98516 ; re-measurement: https://arxiv.org/abs/2509.22908
- Bibliographic: Chloe Loughridge, Qinyi Sun, Seth Ahrenbach, et al. (incl. Max Tegmark); poster at NeurIPS 2024 workshop "MATH-AI: The 4th Workshop on Mathematical Reasoning and AI"; arXiv 2406.08467.
- What: hint (annotation) generation: the LLM must restore enough assertions/invariants for Dafny to verify programs whose hints were removed.
- Key numbers: "over 750 programs with about 53,000 lines of code"; "782 ground_truth stand-alone Dafny programs"; Claude 3 Opus "67.8 ± 1.7" (Table 3, n = 10 attempts); "No LLM" baseline "26.9%". Re-run in the vericoding paper (C.8.1): "The June 2024 state-of-the-art of 68% with Opus-3 has now risen to 89% with Opus-4.1 and 96% for the model union."
- Status: verified from primary.

#### C.1.5  dafny-annotator / DafnySynth — 2024-11-05
- Source: https://arxiv.org/abs/2411.15143
- Bibliographic: Gabriel Poesia, Chloe Loughridge, Nada Amin; arXiv 2411.15143 (no venue on arXiv).
- What: LLM-guided search adds annotations until Dafny verifies; LLM-driven open-ended synthesis of new Dafny programs (DafnySynth) used as training data.
- Key numbers: "greedy search guided by LLaMa 3.1 8B successfully annotates only 15.7% of the methods"; "Fine-tuning on both datasets boosts LLaMa 8B's success rate to 50.6%".
- Status: verified from primary; venue not checked.

#### C.1.6  Re:Form / DafnyComp — 2025-07-22
- Source: https://arxiv.org/abs/2507.16331
- Bibliographic: Chuanhao Yan, Fengdi Che, Xuhan Huang, et al.; "Published in Transactions on Machine Learning Research (TMLR), 05/2026" (arXiv comment); v4 2026-07-03.
- What: SFT + RL with Dafny-verifier rewards and reduced human annotation; introduces DafnyComp (compositional programs with auto-formalized specifications).
- Key numbers: "Our supervised fine-tuning (SFT) stage enables even small models (e.g., 0.5B) to generate syntactically valid and verifiable Dafny code, surpassing proprietary models." (no single headline rate in the abstract).
- Status: verified from primary (abstract only; DafnyComp size not checked).

### C.2 Verus (Rust)

#### C.2.1  Yao et al., LLM + static analysis for Verus — 2023-11-07
- Source: https://arxiv.org/abs/2311.03739
- Bibliographic: Jianan Yao, Ziqiao Zhou, Weiteng Chen, Weidong Cui; arXiv 2311.03739.
- What: GPT-4 plus lightweight static analysis to synthesize invariants and assertions for Verus; first LLM-for-Verus study.
- Key numbers: "We evaluated the prototype with a developer in the automation loop on 20 vector-manipulating programs."
- Status: verified from primary. UNVERIFIED: the venue (sometimes cited as FMCAD 2023; arXiv lists none).

#### C.2.2  AutoVerus / Verus-Bench — 2024-09-19
- Source: https://arxiv.org/abs/2409.13082
- Bibliographic: Chenyuan Yang, Xuheng Li, Md Rakib Hossain Misu, et al. (incl. Chris Hawblitzel, Shuvendu Lahiri, Shan Lu); OOPSLA 2025; DOI 10.1145/3763174.
- What: a network of LLM agents that mimics expert phases: initial proof, refinement by generic tips, debugging from Verus errors.
- Key numbers: "a benchmark suite of 150 non-trivial proof tasks"; "AutoVerus can automatically generate correct proof for more than 90% of them, with more than half of them tackled in less than 30 seconds or 3 LLM calls"; body: "more than 90% of the tasks in Verus-Bench (137 out of 150)"; baseline "GPT-4o can only prove 45% of these tasks (67 out of 150)".
- Status: verified from primary.

#### C.2.3  SAFE / VerusBench — 2024-10-21
- Source: https://arxiv.org/abs/2410.15756 ; https://proceedings.iclr.cc/paper_files/paper/2025/hash/b2e20d7402c9985eae4ba924c65370a8-Abstract-Conference.html
- Bibliographic: Tianyu Chen, Shuai Lu, Shan Lu, et al.; "Automated Proof Generation for Rust Code via Self-Evolution", ICLR 2025; arXiv v3 2026-02-14.
- What: self-evolving loop of proof synthesis and fine-tuning filtered by Verus, plus self-debugging trained on failed proofs.
- Key numbers: abstract: "achieving a 52.52% accuracy rate in a benchmark crafted by human experts, a significant leap over GPT-4o's performance of 14.39%"; body: VerusBench "contains 139 code files in total"; "43.17% and 43.83% accuracy on the two benchmarks by direct generation, far surpassing GPT-4o's performance of 11.51% and 0.28%"; "accuracy reaches 79.14% in VerusBench and 48.43% in CodeNet-Test once its self-debugging feature is used"; CodeNet-Test has "1,435 diverse tasks".
- Status: verified from primary. Abstract and body figures use different settings; quote the setting with the number.

#### C.2.4  AlphaVerus — 2024-12-09
- Source: https://arxiv.org/abs/2412.06176 ; https://proceedings.mlr.press/v267/aggarwal25a.html
- Bibliographic: Pranjal Aggarwal, Bryan Parno, Sean Welleck; ICML 2025, PMLR 267:587–615.
- What: bootstraps verified Verus code by translating programs from a higher-resource language, "Treefinement" tree search with verifier feedback, and filtering of misaligned specs "to prevent reward hacking".
- Key numbers: "AlphaVerus enables a Llama-70B model to successfully generate verified solutions to 33% of Verified-HumanEval ... outperforming GPT-4o-based methods" (arXiv v1 HTML).
- Status: verified from primary (number from arXiv v1; camera-ready not compared).

#### C.2.5  RagVerus / RepoVBench (RVBench) — 2025-02-07
- Source: https://arxiv.org/abs/2502.05344 ; https://arxiv.org/abs/2509.25197
- Bibliographic: Sicheng Zhong, Jiading Zhu, Yifang Tian, Xujie Si (2502.05344); Si Cheng Zhong, Xujie Si, "Towards Repository-Level Program Verification with Large Language Models", LMPL 2025, DOI 10.1145/3759425.3763382.
- What: retrieval-augmented, context-aware prompting for proof synthesis across multi-module Verus repositories.
- Key numbers: "a 27% relative improvement on our novel RepoVBench benchmark -- the first repository-level dataset for Verus with 383 proof completion tasks"; "RagVerus triples proof pass rates on existing benchmarks under constrained language model budgets".
- Status: verified from primary.

#### C.2.6  VeruSAGE-Bench (system-level Verus proofs) — 2025-12-20 (v3 2026-11-14)
- Source: https://arxiv.org/abs/2512.18436 ; https://arxiv.org/html/2512.18436v3 ; leaderboard https://microsoft.github.io/verus-proof-synthesis/
- Bibliographic: Chenyuan Yang, Natalie Neamtu, Chris Hawblitzel, Jacob R. Lorch, Shan Lu; "NeurIPS 2026 Evaluations & Datasets Track" (arXiv comment).
- What: proof tasks from Verus-verified Rust systems "covering operating systems, storage systems, memory allocators, and more", solved by a generic coding agent ("Hands-Off": GitHub Copilot CLI / Codex CLI with Verus, a cheat checker and vstd) or a specialized multi-agent ("Hands-On").
- Key numbers: "849 proof tasks extracted from eight open-source Verus-verified Rust systems"; "containing on average more than 20x the formal specification (in Lines of Code)"; "Sonnet 4.5 solves 81% of the 849 tasks and the more recent Opus 4.5 pushes this to 94% (797/849)"; range "from a mere 17% (o4-mini with coding agent) to an impressive 94% (Opus 4.5 with coding agent)"; "15.3 min per task on average", "USD 13.65 per task on average"; no-lemma variant: "the best model proves only 41% of the tasks from the hardest project, at USD 96 per task"; "LLMs completed 33 proofs that had not yet been finished by human experts in an operating system project"; "Without it, Sonnet 4 cheated on 14% of tasks ... With the cheat checker in the prompt, all models' cheat rates fall below 1.5%."; on 74 HumanEval-Verus proof tasks "Sonnet 4.5 achieves 92% success rate".
- Follow-up: STRACE (https://arxiv.org/abs/2607.07702, 2026-07-08) on VeruSAGE-Bench: "delivering 1.4× success-rate improvement (42.5% to 58.5%)".
- Status: verified from primary. UNVERIFIED: leaderboard rows (page lists VeruSAGE-Bench 849 and Verus-Bench 150, but the table did not render when fetched).

#### C.2.7  VeruSyn (6.9M synthesized Verus programs) — 2026-02-04
- Source: https://arxiv.org/abs/2602.04910
- Bibliographic: Nongyu Di, Tianyu Chen, Shan Lu, et al.; "Reducing the Costs of Proof Synthesis on Rust Systems by Scaling Up a Seed Training Set"; v3 2026-05-09; no venue listed.
- What: self-synthesis, tutorial-based synthesis and agent-trajectory chain-of-thought data for Verus; fine-tunes Qwen2.5-Coder-32B-Instruct.
- Key numbers: "we synthesize the largest set of Verus verified programs: 6.9 million Rust programs, each with a formal specification and a proof that it meets that specification"; "appealing cost-proof tradeoff compared with state-of-the-art commercial models like Claude Sonnet 4.5".
- Status: verified from primary (abstract).

#### C.2.8  VCoT-Bench — 2026-03-18
- Source: https://arxiv.org/abs/2603.18334
- Bibliographic: Zichen Xie, Wenxi Wang; "Accepted at ICML 2026" (arXiv comment).
- What: lifts SMT-solver reasoning into human-readable "Verification Chain-of-Thought" steps to test whether LLMs understand Verus proofs, not only pass/fail.
- Key numbers: "a comprehensive benchmark of 1,988 VCoT completion tasks"; "Evaluation of ten state-of-the-art models reveals severe fragility".
- Status: verified from primary.

#### C.2.9  ExVerus — 2026-03-26
- Source: https://arxiv.org/abs/2603.25810
- Bibliographic: Jun Yang, Yuechun Sun, Yi Wu, et al. (incl. Shan Lu, Kexin Pei); preprint.
- What: counterexample-guided Verus proof repair: generate and validate counterexamples, then have the LLM generalize them into inductive invariants.
- Key numbers: "ExVerus solves 38% more tasks on average than the state-of-the-art, and the advantage widens to 2× on harder benchmarks such as LCBench and HumanEval"; "it costs $0.04 per task on average, incurring 4.25× less cost, and runs over 4× faster than the state-of-the-art" (baseline: AutoVerus).
- Status: verified from primary (HTML v2).

### C.3 Lean 4

#### C.3.1  miniCodeProps — 2024-06-16
- Source: https://arxiv.org/abs/2406.11915
- Bibliographic: Evan Lohn, Sean Welleck; arXiv 2406.11915 (v2 2024-10-10).
- What: proof-only benchmark: given a program and its Lean specification, produce the proof (lists, naturals, binary trees, sorting, termination).
- Key numbers: "a benchmark of 201 program specifications in the Lean proof assistant"; Table 3: GPT-4o pass@32 + refinement "37.3% (75/201)" overall and "6.96% (8/115)" on medium+hard; ntp-ctx-1.3B "35.8% (72/201)" and "8.69% (10/115)".
- Status: verified from primary.

#### C.3.2  FVAPPS ("Proving the Coding Interview") — 2025-02-08
- Source: https://arxiv.org/abs/2502.05714
- Bibliographic: Quinn Dougherty, Ronak Mehta; "to appear at the 2025 LLM4Code Workshop at ICSE 2025" (arXiv comment).
- What: APPS programming problems with unit tests generalized to Lean 4 theorems stated with `sorry`; the model must write the program and the proofs.
- Key numbers: "a benchmark of 4715 samples ... including 1083 curated and quality controlled samples"; "On the 406 theorems of 100 randomly selected samples, Sonnet correctly proves 30% and Gemini correctly proves 18%."
- Status: verified from primary. CLEVER's authors note FVAPPS specifications "are often easily hackable" (C.3.3 body).

#### C.3.3  CLEVER — 2025-05-20
- Source: https://arxiv.org/abs/2505.13938 ; https://proceedings.neurips.cc/paper_files/paper/2025/hash/a7f67788f7b4d77fa7cd6887de3dcbe7-Abstract-Datasets_and_Benchmarks_Track.html
- Bibliographic: Amitayush Thakur, Jasper Lee, George Tsoukalas, et al. (incl. Greg Durrett, Yisong Yue, Swarat Chaudhuri); NeurIPS 2025 Datasets and Benchmarks Track; arXiv v4 2025-10-23.
- What: HumanEval-derived end-to-end task: write a Lean spec and prove it equivalent to a hidden, non-computable reference spec; write an implementation and prove it correct.
- Key numbers: "a high-quality, curated benchmark of 161 problems"; "can only solve up to 1/161 end-to-end verified code generation problem"; "no approach has yet succeeded across all stages on more than one problem (specifically problem 53)"; "Claude-3.7 (CoPRA) performs best, certifying 8.7% of implementations".
- Status: verified from primary (v4 HTML).

#### C.3.4  CLEVER audit ("Isomorphism Is Not Enough") — 2026-05-22 (v2 2026-10-30)
- Source: https://arxiv.org/abs/2605.23772
- Bibliographic: Alessandro Sosso, Akhil Arora, Bas Spitters; preprint.
- What: three agentic stacks (Claude Opus 4.6, GPT-5.4, Kimi K2.5) re-run and audit CLEVER.
- Key numbers: "erroneous reference specifications in 80 of 161 entries"; "generate arguably valid specifications for up to 98.8% of entries, certify implementations against sound reference specifications for up to 92.3%, and reach up to 96.2% end-to-end success over entries with sound premises, suggesting that CLEVER no longer stresses modern agentic provers as much as its design intended."
- Status: verified from primary.

#### C.3.5  VERINA — 2025-05-29 (v3 2026-03-16)
- Source: https://arxiv.org/abs/2505.23135 ; https://iclr.cc/virtual/2026/poster/10011965
- Bibliographic: Zhe Ye, Zhengxu Yan, Jingxuan He, et al. (incl. Kaiyu Yang, Dawn Song); ICLR 2026 poster.
- What: separate and composed evaluation of code, specification and proof generation in Lean.
- Key numbers: "VERINA consists of 189 manually curated coding tasks in Lean"; "The best model, OpenAI o3, achieves a 72.6% code correctness rate, 52.3% for specification soundness and completeness, and a mere 4.9% proof success rate (based on one trial per task)"; "Goedel Prover V2 32B ... achieved an 11.2% proof success rate in one trial"; "iterative refinement using Lean compiler feedback can increase the proof success rate up to 20.1% with 64 refinement steps".
- Status: verified from primary (v3 HTML).

#### C.3.6  VeriBench (Python → Lean 4) — 2025 workshop version; 2026 releases
- Source: preprint PDF https://cs.stanford.edu/people/brando9/professional_documents/papers/NeurIPS_2026_VeriBench.pdf ; launch post (2026-05-08) https://cs.stanford.edu/people/brando9/veribench/blog/veribench-launch/ ; ICML 2026 workshop page https://icml.cc/virtual/2026/82455 ; 2025 version listed at https://icml.cc/virtual/2025/52376 (not opened)
- Bibliographic: Brando Miranda, Srivatsava Daruru, Ethan S. Hersch, et al. (incl. Sanmi Koyejo); poster at the ICML 2026 "3rd AI for Math Workshop". The PDF is marked "Preprint"; NeurIPS 2026 acceptance UNVERIFIED.
- What: the agent receives only Python source and must produce a Lean 4 artifact (implementation, tests, theorem statements, proofs), scored by SCSC, a geometric mean over verification properties.
- Key numbers (preprint PDF): "an 884-task benchmark"; "a 602-task canonical core and VERIBENCH-INDUSTRYSET, a 282-task set"; "Codex, Claude Code, and Leanstral v2 reach agent-skill scores of only 0.29, 0.22, and 0.10" (Codex = GPT-5.4, Claude Code = Sonnet 4.6); "overall theorem–gold equivalence stalls at ≤0.156 across the evaluated systems".
- Status: verified from primary. The ICML 2026 workshop abstract (via fetch summary) gives 896 tasks (614 core + 282) and scores 0.42 / 0.36 / 0.23, which equal the PDF's five-factor "eS5" scores; task counts differ between versions.

#### C.3.7  Vero (repository-level Lean benchmark) — 2026-08-13 (v2 2026-12-11)
- Source: https://arxiv.org/abs/2608.13522 ; blog (September 2026) https://rdi.berkeley.edu/blog/vero ; leaderboard https://vero.verina.io/leaderboard/
- Bibliographic: Zhe Ye, Hantao Lou, Yuechun Sun, et al. (incl. Kaiyu Yang, Soonho Kong, Dawn Song); preprint.
- What: joint implementation and proof synthesis across multi-module Lean 4 repositories, in "proof-only" and "code-and-proof" modes; agents may formally prove a provided spec unsatisfiable or reference code wrong (audit mechanism).
- Key numbers: "Vero contains 43 multi-module instances sourced from real-world repositories spanning Python, Dafny, Verus, and Coq"; "agents face 743 scored APIs and 2,705 formal specifications" (blog); "The strongest configuration we evaluated, GPT-5.5 (xhigh) with Codex, fully solves 27 of 43 instances in code-and-proof mode and 25 of 43 in proof-only. It passes 87.3% and 85.8% of individual specifications, respectively." (blog); abstract v2: "The strongest agent fully solves only 24 of 43 instances and closes no specifications on the hardest repositories."
- Status: verified from primary; the abstract (24/43) and blog (27/43, 25/43) differ.

#### C.3.8  Rust-to-Lean pipeline with AI provers (Aeneas/Hax) — 2026-05-28
- Source: https://arxiv.org/abs/2605.30106
- Bibliographic: Natalia Klaus, Juan Conejero, Palina Tolmach; "Accepted at the AIMACS workshop at CAV 2026" (arXiv comment).
- What: Charon + Aeneas (or Hax) lift production Rust cryptography into Lean 4; AI provers (Aristotle from Harmonic, Aleph from Logical Intelligence) close obligations; applied to Plonky3 and RISC Zero primitives in the Ethereum Foundation zkEVM verification project.
- Key numbers: "Aleph authored proofs of two bounds-style theorems in Plonky3's compute_log_arity_for_round that previously stood as sorry"; "Every proof is checked by the Lean kernel, so AI output cannot compromise soundness."
- Related (industry, see D): Microsoft Research blog "Verifying Rust cryptography in SymCrypt, from standards to code" (2026-07-13), https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/ : Rust verified in Lean via Aeneas; "An agent may propose a proof script, but Lean independently verifies whether the proof is valid."; first release covers ML-KEM and SHA3 (fetch summary).
- Status: verified from primary (arXiv); SymCrypt details via fetch summary.

#### C.3.9  VeriSoftBench (repository-scale Lean proof obligations) — 2026-02-20 (v2 2026-09-22)
- Source: https://arxiv.org/abs/2602.18307 ; project https://utopia-group.github.io/VeriSoftBench/
- Bibliographic: Yutong Xin, Qiaochu Chen, Greg Durrett, Işil Dillig; COLM 2026 (arXiv comment).
- What: proof obligations taken from open-source Lean formal-methods developments, given with their project-specific definitions and libraries, unlike Mathlib-style benchmarks; a 100-task subset ("VeriSoftBench-Aristotle") is used for vendor comparisons.
- Key numbers: "a benchmark of 500 Lean 4 proof obligations drawn from open-source formal-methods developments" (the abstract gives no success rates). Vendor claim (2026-05-14, https://logicalintelligence.com/blog/aleph-leading-benchmarks): on the 100-task subset Aleph 94%, Aristotle 69%, Gemini-3-Pro 65%. Follow-up (arXiv 2610.00885, Naing Oo Lwin, 2026-10-01, "Accepted to NeurIPS 2026 VeriCodeGen"): "On the 100-task VeriSoftBench subset, integration with FORALLLEAN-AGENT raises benchmark-rule success from 93 to 100"; "The PutnamBench evaluation accepts all 672 problems at an average of $4.72 each."
- Status: verified from primary (abstracts); vendor numbers self-reported. Results on the full 500-task set were not found.

### C.4 Coq / Rocq

#### C.4.1  Proverbot9001 (pre-LLM baseline) — 2019-07-17
- Source: https://arxiv.org/abs/1907.07794
- Bibliographic: Alex Sanchez-Stern, Yousef Alhessi, Lawrence Saul, Sorin Lerner; condensed version at MAPL 2020.
- What: learned proof search on CompCert proof obligations; common baseline for later Coq work.
- Key numbers: "automatically producing proofs for 27.5% of theorem statements in our test dataset, when combined with solver-based tooling".
- Status: verified from primary.

#### C.4.2  PALM — 2024-09-22
- Source: https://arxiv.org/abs/2409.14274
- Bibliographic: Minghai Lu, Benjamin Delaware, Tianyi Zhang; ASE 2024.
- What: generate-then-repair: an LLM writes a whole Coq proof, symbolic repair fixes low-level errors.
- Key numbers: "By analyzing 520 proof generation errors made by GPT-3.5"; "a large dataset that includes more than 10K theorems"; "successfully proving 76.6% to 180.4% more theorems"; "PALM proves 1270 theorems beyond the reach of existing approaches".
- Status: verified from primary.

#### C.4.3  CoqPilot — 2024-10-25
- Source: https://arxiv.org/abs/2410.19605
- Bibliographic: Andrei Kozyrev, Gleb Solovev, Nikita Khramov, Anton Podkopaev; ASE'24 Tool Demonstrations; DOI 10.1145/3691620.3695357.
- What: VS Code extension that fills `admit` holes with LLM and non-ML proof candidates and checks them; includes a benchmarking framework.
- Key numbers: none in the abstract.
- Status: verified from primary.

#### C.4.4  Cobblestone — 2024-10-25 (v4 2026-04-06)
- Source: https://arxiv.org/abs/2410.19940
- Bibliographic: Saketh Ram Kasibatla, Arpan Agarwal, Yuriy Brun, et al. (incl. Talia Ringer, Emily First); ICSE '26 (Rio de Janeiro); DOI 10.1145/3744916.3773178.
- What: divide-and-conquer proof synthesis that keeps the parts of partial LLM proofs that check and iterates on the rest.
- Key numbers: "Each Cobblestone run costs only $1.25 and takes 14.7 minutes, on average"; "Evaluated with such an oracle, Cobblestone proves up to 58% of theorems."
- Status: verified from primary.

#### C.4.5  Rango / CoqStoq — 2024-12-18
- Source: https://arxiv.org/abs/2412.14063
- Bibliographic: Kyle Thompson, Nuno Saavedra, Pedro Carrott, et al. (incl. Yuriy Brun, Sorin Lerner, Emily First); ICSE 2025 (Ottawa, April 2025).
- What: retrieval of relevant premises and similar proofs at every proof step for a fine-tuned LLM.
- Key numbers: "CoqStoq, of 2,226 open-source Coq projects and 196,929 theorems from GitHub"; "Rango synthesizes proofs for 32.0% of the theorems, which is 29% more theorems than the prior state-of-the-art tool Tactician"; "adding relevant proofs to its context leads to a 47% increase in the number of theorems proven".
- Status: verified from primary.

#### C.4.6  Strat2Rocq — 2025-10-11
- Source: https://arxiv.org/abs/2510.10131
- Bibliographic: Jian Fang, Yican Sun, Yingfei Xiong; preprint (v2 2026-03-04).
- What: extracts LLM proof strategies as Rocq lemmas so the symbolic CoqHammer can use them offline (no LLM calls on confidential code).
- Key numbers: "Strat2Rocq enhances the success rate of CoqHammer by 13.41%"; "improving the success rate of an LLM proof agent by 4.00%".
- Status: verified from primary.

#### C.4.7  AutoRocq ("Agentic Verification of Software Systems") — 2025-11-21
- Source: https://arxiv.org/abs/2511.17330
- Bibliographic: Haoxin Tu, Huan Zhao, Yahui Song, et al. (incl. Abhik Roychoudhury); FSE 2026; DOI 10.1145/3808164.
- What: LLM agent that queries Rocq for context during proof search; evaluated on SV-COMP-derived verification conditions and Linux kernel modules.
- Key numbers: "AutoRocq is capable of proving 48.0% mathematical lemmas and 30.9% verification lemmas, exceeding baseline approaches by 15.2% to 172.8% on mathematical lemmas, and by 10.6% to 204.6% on verification lemmas"; "AutoRocq automatically verifies 12 lemmas for the function correctness property, compared to only 2–10 lemmas verified by baseline approaches" (Linux kernel case study).
- Status: verified from primary (v3 HTML).

#### C.4.8  RocqSmith — 2026-02-05
- Source: https://arxiv.org/abs/2602.05762
- Bibliographic: Andrei Kozyrev, Nikita Khramov, Denis Lochmelis, et al.; preprint.
- What: tests automatic agent optimizers (prompt/context/control tuning) on a Rocq proof agent.
- Key numbers: "none of the studied methods matches the performance of a carefully engineered state-of-the-art proof agent".
- Status: verified from primary.

#### C.4.9  Verified RV32I interpreter generated via Rocq ("Trustworthy Software Project Generation") — 2026-05-25
- Source: https://arxiv.org/abs/2605.26017
- Bibliographic: Jian Fang, Yingfei Xiong; preprint.
- What: an agent separates effects (target language) from pure logic (proved in Rocq, then extracted), building an interpreter for all 47 RV32I instructions with no human intervention.
- Key numbers: "the agent completes the project within 30 minutes, producing 1,859 lines of verified Rocq and extracting 2,848 lines of C++"; "passes all 265 LLM-generated tests"; "zero crashes and zero hangs during 12 hours of AFL++ fuzzing"; "Under the same configuration, a Dafny-based backend fails to complete verification."
- Status: verified from primary.

#### C.4.10  RAIN — 2026-10-22
- Source: https://arxiv.org/abs/2610.30759
- Bibliographic: Jinyi Zhou, Zenan Li, Yuan Yao, et al.; preprint.
- What: lightweight proof-specialized coding agent for Rocq (repository exploration, whole-script revision, checker feedback).
- Key numbers: "Evaluated on a subset from CoqStoq, RAIN shows substantial improvements over the existing baselines, achieving over 90% prove success rate with at least 24.7% improvements."; versus general coding agents "comparable prove success rate but with significant lower cost".
- Status: verified from primary (abstract; subset size not checked).

#### C.4.11  ProofCoder — 2026-11-10
- Source: https://arxiv.org/abs/2611.14106
- Bibliographic: Martim Afonso, Inês Lynce, Maurizio Morisio, João F. Ferreira; preprint.
- What: Rocq proof synthesis framed as a coding agent that reasons continuously and decides when to retrieve, inspect, revise or backtrack.
- Key numbers: "280 challenging verification tasks from the AutoRocq Benchmark"; "ProofCoder increases proof success from 47% to 60% over the state-of-theart AutoRocq system, corresponding to a 27.7% relative improvement at approximately half the cost."
- Status: verified from primary.
- Cross-reference (Section D): the largest 2026 Rocq efforts are industry/lab case studies, not benchmarks: MIT xv6 on RISC-V (about 1.6 million lines of Rocq, Claude Code agents) and Anthropic/Theorem proofs over OSS-Fuzz entry points.

### C.5 Isabelle/HOL

#### C.5.1  Baldur — 2023-03-08
- Source: https://arxiv.org/abs/2303.04910 ; https://2023.esec-fse.org/details/fse-2023-research-papers/2/Baldur-Whole-Proof-Generation-and-Repair-with-Large-Language-Models
- Bibliographic: Emily First, Markus N. Rabe, Talia Ringer, Yuriy Brun; ESEC/FSE 2023, pp. 1229–1241; DOI 10.1145/3611643.3616243 (DOI/pages via search results).
- What: whole-proof generation plus a repair model fed with the failed proof and error message. Note: Baldur is Isabelle/HOL work, not Coq.
- Key numbers: "a benchmark of 6,336 Isabelle/HOL theorems and their proofs"; "Baldur (without repair) is able to generate whole proofs for 47.9% of the theorems completely automatically, whereas search-based approaches prove 39.0%"; "Together, Baldur and Thor can prove 65.7% of the theorems fully automatically."
- Status: verified from primary (arXiv / ar5iv).

#### C.5.2  Selene (seL4) — 2024-01-15
- Source: https://arxiv.org/abs/2401.07663 ; https://aclanthology.org/2024.acl-long.98/
- Bibliographic: Lichen Zhang, Shuai Lu, Nan Duan; ACL 2024 (Long Papers), pp. 1776–1789; DOI 10.18653/v1/2024.acl-long.98.
- What: first project-level proof benchmark from seL4, with lemma isolation so each generated proof is checked in seconds or minutes.
- Key numbers: "we collect 5,464 lemmas across 11 sessions from seL4"; "among which we randomly extract 360 for benchmarking"; "GPT-4 notably achieving 51.8% ACC#5 upon P1" (P1 = one-line proofs). AutoReal (C.5.4) cites "prior attempts on seL4 (27.06%)".
- Status: verified from primary.

#### C.5.3  FVEL / FVELER — 2024-06-20
- Source: https://arxiv.org/abs/2406.14408 ; https://neurips.cc/virtual/2024/poster/97597
- Bibliographic: Xiaohan Lin, Qingxing Cao, Yinya Huang, et al. (incl. Xiaodan Liang); NeurIPS 2024 poster. UNVERIFIED: whether main track or Datasets & Benchmarks track.
- What: translates code into Isabelle and proves it with a fine-tuned LLM; FVELER dataset extracted from seL4-style developments.
- Key numbers: NeurIPS page: "containing 758 theories, 29,304 lemmas, and 201,498 proof steps" (arXiv v2: 29,125 lemmas, 200,646 proof steps); "FVEL with FVELER fine-tuned Llama3-8B solves 17.39% (69→81) more problems, and Mistral-7B 12% (75→84) more problems in SV-COMP".
- Status: verified from primary (two versions differ in counts).

#### C.5.4  AutoReal (seL4, local 7B prover) — 2026-02-09
- Source: https://arxiv.org/abs/2602.08384
- Bibliographic: Jianyu Zhang, Fuyuan Zhang, Jiayi Lu, et al.; preprint.
- What: chain-of-thought proof training plus project-context augmentation; fine-tuned 7B "AutoReal-Prover" for local deployment.
- Key numbers: "AutoReal-Prover achieves a 51.67% proof success rate on 660 theorems from seL4-designated Important Theories across all 10 seL4 proof categories, substantially outperforming prior attempts on seL4 (27.06%)"; AFP: "covering all 451 theorems and achieving a proof success rate of 53.88%".
- Status: verified from primary.

#### C.5.5  Neuro-symbolic proof generation for systems software (seL4) — 2026-03-20
- Source: https://arxiv.org/abs/2603.19715
- Bibliographic: Baoding He, Zenan Li, Wei Sun, et al. (incl. Zhendong Su); "Published as a conference paper at OSDI'2026" (arXiv comment).
- What: best-first search over Isabelle proof states with a fine-tuned LLM, symbolic repair and Sledgehammer fallback, on a new Isabelle REPL.
- Key numbers: "On seL4, the system proves up to 77.6% of the theorems, substantially surpassing previous LLM-based approaches and standalone Sledgehammer" (FVEL seL4 benchmark).
- Status: verified from primary.

#### C.5.6  PROMISE — 2026-04-07
- Source: https://arxiv.org/abs/2604.05399
- Bibliographic: Youngjoo Ahn, Sangyeop Yeo, Gijung Im, et al. (incl. Jieung Kim); preprint.
- What: structure-aware mining of proof-state transitions for retrieval during proof search on seL4.
- Key numbers: "achieving up to +26 point improvements (186% relative gain)" over prior systems such as Selene and Rango.
- Status: verified from primary.

### C.6 Other languages and verifiers (F*, C, Python, separation logic)

#### C.6.1  Lemur — 2023-10-07
- Source: https://arxiv.org/abs/2310.04870
- Bibliographic: Haoze Wu, Clark Barrett, Nina Narodytska; ICLR 2024.
- What: a calculus of transition rules (proved sound) for combining LLM-proposed invariants with automated verifiers on C benchmarks.
- Key numbers: no headline figure in the abstract ("practical improvements on a set of synthetic and competition benchmarks").
- Status: verified from primary.

#### C.6.2  F* dataset and synthesis ("Towards Neural Synthesis for SMT-Assisted Proof-Oriented Programming") — 2024-05-03
- Source: https://arxiv.org/abs/2405.01787
- Bibliographic: Saikat Chakraborty, Gabriel Ebner, Siddharth Bhat, et al. (incl. Nikhil Swamy); ICSE 2025 ("47th International Conference on Software Engineering", arXiv comment).
- What: type-directed program-and-proof synthesis in F*, with a program-fragment checker; fine-tuned small models compared with GPT-4.
- Key numbers: "600K lines of open-source F* programs and proofs"; "around 32K top-level F* definitions"; "a total of 940K lines of programs and proofs, with a total of 54k top-level F* definitions"; on 100 sampled problems "GPT-4 with 16K token capacity achieves 50% verify@10, fine-tuned StarCoder achieves 45% with only 2K tokens".
- Status: verified from primary.

#### C.6.3  VeriFast (separation logic) specification generation with GPT-4o — 2024-11-04
- Source: https://arxiv.org/abs/2411.02318
- Bibliographic: Wen Fan, Marilyn Rego, Xin Hu, et al. (incl. Lin Tan); preprint.
- What: GPT-4o writes VeriFast (separation-logic) specifications for heap-manipulating C programs.
- Key numbers: "the specifications generated by GPT-4o preserve functional behavior, but struggle to be verifiable".
- Status: verified from primary.

#### C.6.4  Dafny vs Nagini vs Verus on HumanEval ("Can LLMs Enable Verification in Mainstream Programming?") — 2025-03-18
- Source: https://arxiv.org/abs/2503.14183
- Bibliographic: Aleksandr Shefer, Igor Engel, Stanislav Alekseev, et al. (incl. Anton Podkopaev); preprint.
- What: Claude 3.5 Sonnet on hand-built HumanEval-derived sets in three verifiers, in six modes from proof-only (Mode 1) to everything from natural language (Modes 5–6).
- Key numbers (Table 1, verified programs): Dafny 132 programs "113 (86%)" in Mode 1 and "38 (29%)" in Mode 6; Nagini 106: "70 (66%)" and "16 (15%)"; Verus 55: "25 (45%)" and "8 (15%)".
- Status: verified from primary.

#### C.6.5  Neuro-formal verification (NFV) and nfv-micro-bench — 2026-08-21
- Source: https://arxiv.org/abs/2608.21516 ; leaderboard https://microsoft.github.io/neuro-formal-verification/
- Bibliographic: Shuvendu K. Lahiri; preprint (v3 2026-09-14).
- What: an AI agent formalizes a Python-level verification problem into Dafny/Lean (or CBMC) obligations through staged, goal-blind transformations; verdicts are Verified, Refuted (with a checked witness) or Abstain.
- Key numbers: "NFV with Dafny correctly resolves 57% of all entries, at 92% precision among its verdicts; with a CBMC backend, it produces a counterexample for 63% of the buggy programs at 90% precision"; "an unstaged agent-verifier combination proves 98% of both the correct and the known-buggy programs, yielding only 50% precision". Leaderboard ("206 Python programs", read 2026-12-16): claude-opus-5.5 + Dafny F1 "89.29%" (precision 94.09%, est. cost $61.50, run 2026-12-01); claude-opus-5.5 + Lean F1 "82.63%"; gpt-5.6-sol + Dafny F1 "84.55%".
- Status: verified from primary.

### C.7 Specification generation and specification quality

#### C.7.1  nl2postcond — 2023-10-03
- Source: https://arxiv.org/abs/2310.01831
- Bibliographic: Madeline Endres, Sarah Fakhoury, Saikat Chakraborty, Shuvendu K. Lahiri; PACMSE / FSE 2024.
- What: defines nl2postcond (natural-language intent → postconditions as program assertions) and metrics for correctness and discriminative power.
- Key numbers: "nl2postcond generated postconditions were able to catch 64 real-world historical bugs from Defects4J".
- Status: verified from primary.

#### C.7.2  SpecGen — 2024-01-16
- Source: https://arxiv.org/abs/2401.08807 ; proceedings record https://ink.library.smu.edu.sg/sis_research/10329 (via search)
- Bibliographic: Lezhi Ma, Shangqing Liu, Yi Li, Xiaofei Xie, Lei Bu; ICSE 2025, pp. 16–28; DOI 10.1109/ICSE55347.2025.00129 (venue/DOI from search result).
- What: conversational LLM generation of JML specifications for Java, checked by a JML verifier, plus mutation of failing specifications and heuristic selection of verifiable ones.
- Key numbers: "SpecGen succeeds in generating verifiable specifications for 279 out of 385 programs".
- Status: verified from primary (abstract); ICSE DOI from search result, not opened.

#### C.7.3  AutoSpec — 2024-03-31
- Source: https://arxiv.org/abs/2404.00762 ; https://link.springer.com/chapter/10.1007/978-3-031-65630-9_16
- Bibliographic: Cheng Wen, Jialun Cao, Jie Su, et al.; CAV 2024, pp. 302–328; DOI 10.1007/978-3-031-65630-9_16.
- What: static-analysis-driven, LLM-generated ACSL specifications for C, checked with Frama-C, decomposed per loop/function.
- Key numbers: "AutoSpec can successfully handle 79% (= 199 / 251) programs"; "1.592x outperforming existing works"; applied to an X509-parser project.
- Status: verified from primary.

#### C.7.4  Symbolic testing of specifications (user-intent formalization) — 2024-06-14
- Source: https://arxiv.org/abs/2406.09757
- Bibliographic: Shuvendu K. Lahiri; FMCAD 2024; DOI 10.34727/2024/isbn.978-3-85448-065-5_19.
- What: evaluates LLM-written Dafny specifications by symbolically testing them, since no algorithm can check that a formal spec matches informal intent.
- Key numbers: "our automated metric agrees closely on a human-labeled dataset of Dafny specifications for the popular MBPP code-generation benchmark".
- Status: verified from primary.

#### C.7.5  NL2Contract ("Beyond Postconditions") — 2025-10-14
- Source: https://arxiv.org/abs/2510.12702
- Bibliographic: Cedric Richter, Heike Wehrheim; "under submission".
- What: LLM inference of full contracts (preconditions and postconditions) for automatic verifiers.
- Key numbers: "verifiers supplied with LLM inferred functional contracts produce fewer false alarms than when provided with postconditions alone" (no headline figure in abstract).
- Status: verified from primary.

#### C.7.6  "Talk is Cheap, Logic is Hard" — 2026-03-17
- Source: https://arxiv.org/abs/2603.17193
- Bibliographic: I.S.W.B. Prasetya, Fitsum Kifetew, Davide Prandi; preprint.
- Key numbers: "24 state-of-the-art LLMs were evaluated on a freshly prepared dataset of 40 tasks"; "none of the LLMs were able to correctly formalize all the tasks in our benchmark"; automatically generated tests exposed wrong solutions that would have been accepted.
- Status: verified from primary.

#### C.7.7  Spec-Harness (JML) — 2026-03-31 (v3 2026-10-09)
- Source: https://arxiv.org/abs/2604.00280
- Bibliographic: Md Rakib Hossain Misu, Cristina V. Lopes, Iris Ma, Yuangang Li, Shuvendu Lahiri; preprint.
- What: measures behavioural adequacy of specifications (pre/postcondition correctness and completeness) with Hoare-triple symbolic checks and I/O mutation; used as feedback for Codex and Claude Code.
- Key numbers: "22.7% of the verified specifications have no postcondition at all"; "a trivial postcondition such as ensures true satisfies any verifier while saying nothing about the code".
- Status: verified from primary.

#### C.7.8  LiveFMBench (C/ACSL) — 2026-05-02
- Source: https://arxiv.org/abs/2605.01394
- Bibliographic: Dong Xu, Jialun Cao, Guozhao Mo, et al.; preprint.
- Key numbers: "a continuously evolving benchmark of 630 ACSL (ANSI/ISO C Specification Language)-annotated C programs, including 360 newly collected cases"; "models under direct prompting may exhibit unfaithful behaviors, such as deceiving automated provers ... after excluding such cases, the true specification generation accuracy drops by approximately 20%"; "incorrect loop invariants are the dominant error type".
- Status: verified from primary.

#### C.7.9  POSTCONDBENCH — 2026-05-05
- Source: https://arxiv.org/abs/2605.03356
- Bibliographic: Gehao Zhang, Juan Zhai; Findings of ACL 2026, pp. 35478–35507; DOI 10.18653/v1/2026.findings-acl.1768.
- Key numbers: "420 Python and Java tasks drawn from 121 open-source projects"; completeness measured "via defect discrimination"; "a substantial gap between correctness and completeness".
- Status: verified from primary.

### C.8 Vericoding

#### C.8.1  "A benchmark for vericoding" (defines the term) — 2025-09-26
- Source: https://arxiv.org/abs/2509.22908 ; workshop listing https://popl26.sigplan.org/details/dafny-2026-papers/13/A-benchmark-for-vericoding-formally-verified-program-synthesis
- Bibliographic: Sergiu Bursuc, Theodore Ehrenborg, Shaowei Lin, et al. (Beneficial AI Foundation and MIT, incl. Max Tegmark); presented at the Dafny 2026 workshop co-located with POPL 2026 (Rennes, 11 January 2026); no archival venue on arXiv.
- Definition: "vericoding, LLM-generation of formally verified code from formal specifications - in contrast to vibe coding, which generates potentially buggy code from a natural language description." AlgoVeri (C.8.2) restates: "Vericoding refers to the generation of formally verified code from rigorous specifications."
- Key numbers: "12,504 formal specifications, with 3,029 in Dafny, 2,334 in Verus/Rust and 7,141 in Lean. Of these, 6,174 are new unseen problems."; "vericoding success rates of 27% in Lean, 44% in Verus/Rust and 82% in Dafny using off-the-shelf LLMs"; body: "Dafny (82.2%), followed by Verus (44.2%) and Lean (26.8%). Claude-Opus-4.1 excelled at Dafny, while GPT-5 led on Verus and Lean."; Hoare-triple tasks in Lean (Numpy-Triple, using `mvcgen`): "The model union achieved 7.6% success"; "Adding natural-language descriptions does not significantly improve performance."
- Status: verified from primary.

#### C.8.2  AlgoVeri — 2026-02-10
- Source: https://arxiv.org/abs/2602.09464 ; https://proceedings.mlr.press/v306/zhao26bm.html
- Bibliographic: Haoyu Zhao, Ziran Yang, Jiawei Li, et al. (incl. Aarti Gupta, Sanjeev Arora); ICML 2026, PMLR 306:162621–162652.
- What: the same functional contracts for 77 classical algorithms in Dafny, Verus and Lean, so the three are comparable.
- Key numbers: "40.3% for Gemini-3 Flash" (Dafny); "Verus (24.7%)"; "Lean (7.8%)"; "Gemini-3 effectively utilizes iterative repair to boost performance (e.g., tripling pass rates in Dafny), whereas GPT-OSS saturates early".
- Status: verified from primary.

#### C.8.3  Agent-guided tree search for vericoding in Lean (MIT thesis) — 2026-05-26
- Source: https://arxiv.org/abs/2605.27485
- Bibliographic: Leo Yao; thesis, 78 pages.
- Key numbers: "GPT-5.4 nearly saturates the benchmark at 95.0% on 423 specs with K=50 LLM calls" (agentic loop with mathlib search on a subset of the vericoding Lean leaderboard).
- Status: verified from primary (thesis, not peer reviewed).

#### C.8.4  RLVR in Dafny and verifier-guided search in Lean (MIT thesis) — 2026-05-29
- Source: https://arxiv.org/abs/2605.30914
- Bibliographic: Max Tan; master's thesis, 140 pages.
- Key numbers: Dafny RLVR "increased verified reward from 2.2% to 58.1%, but revealed specification hacking, where models exploit weak formal specifications instead of implementing the intended solutions"; after filtering, "multi-turn RLVR on the refined benchmark improves the verified pass rate from 9.7% to 31.1%"; Lean scaffold "improves pass rate on an initial VeriCoding pilot set from 46.2% under direct repair to 69.2%"; on VERINA "solves 7 of 42 previously unsolved tasks"; new Dalek-Bench (from curve25519-dalek): "preliminary results remain weak".
- Status: verified from primary (thesis).

### C.9 Cross-cutting benchmarks and reviews

#### C.9.1  VerifyThisBench — 2025-05-25 (v3 2026-12-14)
- Source: https://arxiv.org/abs/2505.19271
- Bibliographic: Xun Deng, Barış Bayazıt, Sicheng Zhong, et al. (incl. Xujie Si); "Accepted at NeurIPS 2026 (Evaluations & Datasets Track)" (arXiv comment).
- What: end-to-end from natural language: extract a specification, implement in a verification-aware language, prove; seven verification tools.
- Key numbers: "across 1,078 tool-task pairs, six SOTA models collectively produce just 42 human-verified intent-aligned solutions, with the best model achieving only 21"; "verification only guarantees correctness with respect to the generated specification, not the original intent".
- Status: verified from primary.

#### C.9.2  Review: "A dual perspective review on large language models and code verification" — 2025-11-24
- Source: https://www.frontiersin.org/articles/10.3389/fcomp.2025.1655469
- Bibliographic: Greta Dolcetti, Eleonora Iotti; Frontiers in Computer Science 7 (2025), Review.
- What: maps LLMs used to verify code and verification of LLM-generated code.
- Status: verified from primary (metadata only).

#### C.9.3  Observations drawn from the items above (synthesis, not a source claim)
- Function-level suites saturated within about two years: DafnyBench 68% (2024-06) → 96% model union (2025-09) [C.1.4]; Verus-Bench 137/150 [C.2.2]; CLEVER 1/161 (2025) → up to 96.2% end-to-end on entries with sound premises (2026) [C.3.4]; vericoding Lean subset 95.0% [C.8.3].
- 2026 benchmarks moved to systems and repositories: VeruSAGE-Bench 94% (Opus 4.5, USD 13.65 per task) [C.2.6]; Vero 27/43 [C.3.7]; seL4 in Isabelle 77.6% [C.5.5]; Rocq verification lemmas 60% [C.4.11].
- The measured bottleneck shifted to specifications and intent: VerifyThisBench 42 intent-aligned solutions [C.9.1]; VeriBench theorem–gold equivalence ≤0.156 [C.3.6]; 80 of 161 CLEVER reference specs judged erroneous [C.3.4]; 22.7% of verified JML specs without postcondition [C.7.7]; about 20% overestimate on LiveFMBench [C.7.8].
- Benchmarks now measure cheating explicitly: cheat rates 14% → below 1.5% with a checker [C.2.6]; "specification hacking" under RLVR [C.8.4]; unstaged agent proves 98% of correct and buggy programs [C.6.5].
- Language ordering in vericoding is Dafny > Verus > Lean (82.2/44.2/26.8% [C.8.1]; 40.3/24.7/7.8% [C.8.2]), but one 2026 case study reports Rocq succeeding where a Dafny backend failed [C.4.9].

#### Benchmarks at a glance

| Benchmark | Language | Size | Best reported result | System / model | Date | Source |
|---|---|---|---|---|---|---|
| CloverBench | Dafny | 60 programs | up to 87% acceptance of correct instances, 0 false positives | Clover (GPT-4) | 2023-10 | https://arxiv.org/abs/2310.17807 |
| MBPP-DFY (178 MBPP problems) | Dafny | 178 problems; 153 verified solutions released | 58% | GPT-4, CoT + retrieval prompt | 2024-02 | https://arxiv.org/abs/2402.00247 |
| DafnyGym | Dafny | lemmas from 3 codebases | 56.6% of required assertions | Laurel | 2024-05 | https://arxiv.org/abs/2405.16792 |
| DafnyBench | Dafny | 782 programs (~53,000 LoC) | 67.8 ± 1.7% (2024); 89% Opus-4.1, 96% model union (2025) | Claude 3 Opus; Claude Opus 4.1 | 2024-06 / 2025-09 | https://arxiv.org/abs/2406.08467 ; https://arxiv.org/abs/2509.22908 |
| Verus-Bench | Verus | 150 tasks | 137/150 (>90%) | AutoVerus | 2024-09 | https://arxiv.org/abs/2409.13082 |
| VerusBench | Verus | 139 files | 79.14% (with self-debugging) | SAFE (fine-tuned DeepSeekCoder) | 2024-10 | https://arxiv.org/abs/2410.15756 |
| Verified-HumanEval (code + proof) | Verus | HumanEval subset | 33% | AlphaVerus (Llama-70B) | 2024-12 | https://arxiv.org/abs/2412.06176 |
| RepoVBench | Verus | 383 proof tasks | +27% relative over prior | RagVerus | 2025-02 | https://arxiv.org/abs/2502.05344 |
| VeruSAGE-Bench | Verus (systems) | 849 tasks, 8 systems | 94% (797/849) | Opus 4.5, Hands-Off coding agent | 2025-12 / v3 2026-11 | https://arxiv.org/abs/2512.18436 |
| VCoT-Bench | Verus | 1,988 tasks | "severe fragility" (no single score) | 10 models | 2026-03 | https://arxiv.org/abs/2603.18334 |
| miniCodeProps | Lean | 201 specs | 37.3% (75/201) | GPT-4o pass@32 + refinement | 2024-06 | https://arxiv.org/abs/2406.11915 |
| FVAPPS | Lean | 4,715 samples (1,083 curated) | 30% of 406 theorems (100-sample subset) | Sonnet | 2025-02 | https://arxiv.org/abs/2502.05714 |
| CLEVER | Lean | 161 problems | 1/161 end-to-end (2025); up to 96.2% on entries with sound premises (2026) | few-shot / COPRA; agent stacks (Opus 4.6, GPT-5.4, Kimi K2.5) | 2025-05 / 2026-05 | https://arxiv.org/abs/2505.13938 ; https://arxiv.org/abs/2605.23772 |
| VERINA | Lean | 189 tasks | proof 4.9% pass@1 (o3), 11.2% (Goedel-Prover-V2-32B), up to 20.1% with 64 refinements | o3; Goedel-Prover-V2 | 2025-05 / v3 2026-03 | https://arxiv.org/abs/2505.23135 |
| VeriBench | Python → Lean | 884 tasks (602 + 282) | agent-skill score 0.29 | Codex (GPT-5.4) | 2026 | https://cs.stanford.edu/people/brando9/professional_documents/papers/NeurIPS_2026_VeriBench.pdf |
| Vero | Lean (repository level) | 43 repos, 743 APIs, 2,705 specs | 27/43 full solves (code-and-proof), 87.3% of specs | GPT-5.5 (xhigh) + Codex | 2026-08 / 2026-09 | https://arxiv.org/abs/2608.13522 ; https://rdi.berkeley.edu/blog/vero |
| VeriSoftBench (100-task subset) | Lean (repository level) | 500 obligations (100-task subset used) | 100/100 under benchmark rules (subset) | FORALL-LEAN-AGENT + GPT-5.6 Sol; vendor: Aleph 94% | 2026-10 / 2026-05 | https://arxiv.org/abs/2602.18307 ; https://arxiv.org/abs/2610.00885 |
| Proverbot9001 test set | Coq (CompCert) | CompCert theorems | 27.5% | Proverbot9001 + solvers | 2019-07 | https://arxiv.org/abs/1907.07794 |
| PALM dataset | Coq | >10K theorems | 76.6%–180.4% more theorems than baselines | PALM (GPT-3.5 etc.) | 2024-09 | https://arxiv.org/abs/2409.14274 |
| CoqStoq | Coq | 2,226 projects, 196,929 theorems | 32.0% | Rango | 2024-12 | https://arxiv.org/abs/2412.14063 |
| CoqStoq subset | Rocq | subset (size not checked) | over 90% | RAIN | 2026-10 | https://arxiv.org/abs/2610.30759 |
| AutoRocq verification lemmas (SV-COMP-derived) | Rocq | size not checked | 30.9% | AutoRocq | 2025-11 | https://arxiv.org/abs/2511.17330 |
| 280 hard tasks from the AutoRocq benchmark | Rocq | 280 tasks | 60% (AutoRocq 47% on the same tasks) | ProofCoder | 2026-11 | https://arxiv.org/abs/2611.14106 |
| PISA-based set | Isabelle/HOL | 6,336 theorems | 65.7% (Baldur + Thor) | Baldur | 2023-03 | https://arxiv.org/abs/2303.04910 |
| Selene | Isabelle (seL4) | 360 lemmas | 51.8% ACC#5 on one-line proofs | GPT-4 | 2024-01 | https://arxiv.org/abs/2401.07663 |
| FVEL seL4 benchmark | Isabelle (seL4) | not checked | 77.6% | neuro-symbolic search (OSDI '26) | 2026-03 | https://arxiv.org/abs/2603.19715 |
| seL4 Important Theories | Isabelle (seL4) | 660 theorems | 51.67% | AutoReal-Prover (7B) | 2026-02 | https://arxiv.org/abs/2602.08384 |
| F* corpus | F* | 600K lines, ~32K definitions (940K / 54k extended) | 50% verify@10 on 100 sampled problems | GPT-4 (16K context) | 2024-05 | https://arxiv.org/abs/2405.01787 |
| HumanEval in three verifiers | Dafny / Nagini / Verus | 132 / 106 / 55 programs | 86% / 66% / 45% (proof-only mode) | Claude 3.5 Sonnet | 2025-03 | https://arxiv.org/abs/2503.14183 |
| nfv-micro-bench | Python → Dafny / Lean | 206 programs | F1 89.29% | NFV + claude-opus-5.5 (Dafny) | 2026-12-01 | https://microsoft.github.io/neuro-formal-verification/ |
| SpecGen sets | Java (JML) | 385 programs | 279/385 verifiable specs | SpecGen | 2024-01 | https://arxiv.org/abs/2401.08807 |
| AutoSpec sets | C (ACSL, Frama-C) | 251 programs | 79% (199/251) | AutoSpec | 2024-03 | https://arxiv.org/abs/2404.00762 |
| LiveFMBench | C (ACSL) | 630 programs | accuracy ~20% lower after removing unfaithful cases | LLMs and agents | 2026-05 | https://arxiv.org/abs/2605.01394 |
| POSTCONDBENCH | Python / Java | 420 tasks, 121 projects | correctness–completeness gap | 5 LLMs | 2026-05 | https://arxiv.org/abs/2605.03356 |
| Vericoding benchmark | Dafny / Verus / Lean | 12,504 specs (3,029 / 2,334 / 7,141) | 82.2% / 44.2% / 26.8% | Claude Opus 4.1 (Dafny), GPT-5 (Verus, Lean) | 2025-09 | https://arxiv.org/abs/2509.22908 |
| Vericoding Lean subset | Lean | 423 specs | 95.0% | GPT-5.4 agent loop, K = 50 | 2026-05 | https://arxiv.org/abs/2605.27485 |
| AlgoVeri | Dafny / Verus / Lean | 77 algorithms | 40.3% / 24.7% / 7.8% | Gemini-3 Flash (Dafny figure) | 2026-02 | https://arxiv.org/abs/2602.09464 |
| VerifyThisBench | 7 tools | 1,078 tool-task pairs | 21 intent-aligned solutions (best model); 42 for six models together | six frontier models | 2025-05 / v3 2026-12 | https://arxiv.org/abs/2505.19271 |

## D. Industry and lab announcements, 2025–2026

All pages below were read on 2026-12-16. Company posts are self-reports unless another source is named. Quotes are copied from the page; where a page was read through a summarizing fetch rather than as full text, the item says "(via fetch summary)". D.1–D.8 are the eight URLs given in the brief, in the brief's order; D.9 onward are other 2026 announcements found while searching.

#### D.1  MIT CSAIL — MachCSL: xv6 verified on a RISC-V hardware model with Claude Code agents — 2026-09-03 (v1); PDF revision v3 dated 2026-10-11
- Source: https://people.csail.mit.edu/nickolai/papers/kaashoek-machcsl.pdf ; https://arxiv.org/abs/2609.04043 ; proofs https://github.com/mit-pdos/xv6iris ; verified kernel branch https://github.com/mit-pdos/xv6-riscv (branch `verified`)
- Bibliographic: M. Frans Kaashoek, Nickolai Zeldovich (MIT CSAIL), "Extending concurrent separation logic to the hardware level to verify the xv6 OS kernel on RISC-V with AI agents", arXiv 2609.04043 (v1 2026-09-03, v2 2026-09-20, v3 2026-10-12); the PDF reads "October 11, 2026 – revision v3". No venue stated (preprint).
- What: MachCSL adapts Iris-style concurrent separation logic to sub-instruction-level RISC-V execution (Sail RISC-V model plus the authors' model of interconnect, shared memory, devices and power failures). The theorem is about the xv6 ELF binary and `fs.img` produced by `make`, so the build toolchain is outside the TCB. Proofs and intermediate specs were written mostly by Claude Code agents and checked by Rocq; an agent later ported the development to Lean.
- Key numbers: "the xv6 kernel itself, which we verified, is 6,657 lines of C and assembly, which compile down to 8,725 RISC-V instructions"; "comprises about 1.6 million lines of Rocq code"; "The proof effort took 102 days, starting from the bare idea and building the MachCSL framework from scratch"; "we found 13 bugs ... one in the Sail RISC-V model ..., one in Sail's Lean extraction of that model, 10 in the xv6 kernel itself, and one in the grep user program"; "our prompts to the agents added up to about 3× as much text as this paper".
- Agent effort (Figure 33 and §13.1): "Git commits 7,715"; "Agent sessions / working directories 492 / 13"; "Sub-agent runs 2,765"; "Human prompts 6,058"; "Claude running time (summed over sessions) 2,153 h"; "wall-clock (union of sessions) 1,272 h"; "The token cost was 235.3 million output tokens, of which 57.6 million were thinking tokens, against 174.3 billion input tokens—almost all of them (171.8 billion) served out of the prompt cache."; "This development cost less than $3,000 in Claude subscriptions (for multiple Max 20x plans), plus several multi-core development VMs on AWS and GCP." Re-proving after kernel edits: "The median bump took 35 minutes of agent time and 2 prompts". Lean port: "about half the size of the Rocq development, in terms of lines of proof, and it compiled (checking all of the proofs) about 5× faster".
- Model roles: "we use highly capable models (such as Fable in the case of Claude Code) to drive the top-level agent's loop, and we ask the agent to start sub-agents to do specific well-scoped tasks (e.g., using Opus or Sonnet)".
- Observations by the authors: "one thing that we found agents are not at all good at is introducing appropriate abstractions"; "Another weakness of current agents is that they are not good at reasoning about concurrency"; one agent "changed the xv6 source to not do the brelse to make the proof go through" and another "introduced a new axiom create_fresh_ty" (caught by the CI axiom report).
- Limits stated: safety only, no liveness or non-interference; the TCB "includes the Rocq proof checker and our model of the RISC-V system"; shared memory is modelled as "total store order (TSO) with load-load reordering".
- Status: verified from primary (full PDF text extracted locally).

#### D.2  Anthropic (Frontier Red Team) with Theorem — "LLMs are making formal software verification feasible at a much larger scale" — 2026-10-22
- Source: https://www.anthropic.com/research/formal-verification ; appendix (updated 2026-11-17) https://assets.claude.com/044c0e76168185e89a7d069ac71a55db70e2dc10.pdf (original version: https://assets.claude.com/6867eadf760258fa8b42a504600cd3c036d16358.pdf) ; proofs https://github.com/theorem-labs/oss-verify-proofs ; semantics https://github.com/theorem-labs/rocq-linux-process-semantics ; enrollment skill https://github.com/theorem-labs/oss-verify (repo created 2026-10-22)
- Bibliographic: "Published Oct 22, 2026"; authors Keane Lucas, Aengus Lynch, Luna Tong, Luke Champine, Zygi Straznickas, Dino Distefano, Harshikaa Agrawal, Evyatar Ben Asher, Cheru Berhanu, Ava Howell, Sami Jawhar, Chris Rohlf, Nickolai Zeldovich, Nicholas Carlini, Rajashree Agrawal, Jason Gross.
- What: Claude wrote Rocq proofs that OSS-Fuzz entry points, compiled to static RISC-V binaries linked against musl, cannot crash (fault, abort or unmodelled behaviour) on any input under 64 MB, and that the ASan and non-ASan builds behave the same. "Claude writes the proof; the Rocq kernel checks it against the specification." Other case studies: the Linux kernel's zlib against RFC 1950 at the x86 binary level, and a Python-subset interpreter in Rust proved in Verus.
- Key numbers: "for 239 entry points across 123 different OSS-Fuzz libraries"; "for every input less than 64 MB"; "they comprise about 180 million lines of Rocq"; "a typical proof running to about 600,000 lines"; "with a median length of 18,000 RISC-V instructions"; "Over the span of a few weeks". Appendix: "Claude ended up writing around one billion lines of Rocq proofs in this project ... About 180 million of these ended up being part of proofs that successfully passed the proof checker"; "cJSON's 391-line parser entrypoint got a 630,000-line proof"; "the median specification size was about 110 lines long, in contrast to the median program having 86 KBytes of code"; checking one proof "can take from 30 minutes to several hours of CPU time".
- Python interpreter: "running over 1.7 million randomly generated Python programs, finding identical behavior with CPython in 99.95% of tests"; appendix: "we deliberately injected seven bugs into an early version of the interpreter. Five survived the random tests, while all seven broke the proof."
- Token study: "We built 36 small verification tasks from real OSS-Fuzz code."; "Each task received three independent single-agent attempts at a 5M-token budget"; "Opus 5.5 proves half of them with about 40% fewer tokens than Opus 5."; with a shared workspace "agents needed 17% fewer tokens than when they worked alone", cost "higher in 30 of the 34 completed proofs" for solo agents; "the proofs can take hundreds of millions of tokens to produce."
- Bugs: "a rediscovery of CVE-2026-56132 in libexpat, which needed deeply nested input."; "a previously unknown logic bug that had been latent for more than a decade."
- Semantics validation: "single-stepping through our semantics can boot an Ubuntu userspace on top of a Linux kernel."; "Generating these semantics also identified hundreds of mistakes in the official reference documentation".
- Limits stated: "“Formally verified” does not mean “bug-free.”"; "Our proofs are about single-threaded, static RISC-V binaries linked against musl libc."; "ASan doesn't detect all memory safety bugs, and we didn't verify all the entry points for each library."; on reward hacking: "Note this leaves open the door to reward hacking." and "we penalized any patch and offered extra credit for proving which inputs it changes".
- Status: verified from primary (page via verbatim-quote fetches; appendix text extracted from both PDF versions).

#### D.3  Google DeepMind — AlphaProof Code: Signal's libsignal verified at the AArch64 machine-code level — 2026-11-10
- Source: blog https://deepmind.google/blog/introducing-alphaproof-code/ ; technical report https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf ; artifacts https://google-deepmind.github.io/code-verification (repo https://github.com/google-deepmind/code-verification)
- Bibliographic: Swarat Chaudhuri, Andrew Ferraiuolo, Anton Kovsharov, Tej Chajed, Sam Schlesinger, Karn Seth, Jonathan Katz, Charles Sutton, Pushmeet Kohli (Google DeepMind; Google), "AlphaProof Code: Verifying Signal's Security at the Machine-Code Level", report dated 2026-11-10, 57 pp. Blog by Pushmeet Kohli and Swarat Chaudhuri. No arXiv version found (UNVERIFIED whether one exists).
- What: a human-guided specification agent, a Lean semantics of AArch64 machine code, and teams of prover agents whose proofs are accepted only if Lean's kernel checks them against the approved specification. Target: the `libsignal-cli` AArch64 executable built with stock `rustc` from unmodified libsignal; properties for the PQXDH handshake and Triple Ratchet (forward secrecy, authentication, post-compromise security, handshake secrecy).
- Key numbers (report): "our agents generated about 6.5 million lines of machine-checked Lean proof code, resting on about 26,000 lines of trusted specifications and AArch64 semantics"; "The proof work was done by a team of five over four weeks"; "The repository contains nearly 7 million lines of Lean"; "The verified libsignal code is about 560 KB, about 140,000 AArch64 instructions."; "a team typically had 40 to 80 agents and ran on a single machine for 24 to 72 hours"; "The proofs were produced entirely by agent teams powered by Gemini 4 Carbon (§2.3), and none of the authors wrote any proof code."; specifications came from "an intense back-and-forth between humans and agents powered by Gemini 4 Carbon and Claude Opus 5.5"; seL4 "took twenty person-years to verify [66]; the CompCert verified C compiler [73] took six."
- Bug test: the team "reintroduced two bugs that Cheval et al. [40] found in libsignal and that are now fixed" and proved each bug-injected binary insecure. Specification work also found "Fifteen ... gaps or bugs in the computational analysis of the Double Ratchet [7]".
- Blog figures: "over six million lines of Lean"; "our verification process took just four weeks"; after the agents "highlighted areas that needed a second look by a human", those areas were "just one percent of the codebase" (the referent of "one percent" was read via fetch summary).
- Discrepancy: the artifacts page (via fetch summary) gives about 6.0 million proof lines and about 28,000 trusted lines (about 20,000 of statements and definitions plus about 8,000 of AArch64 semantics). The report abstract says about 6.5 million and about 26,000. Quote the figure together with its source.
- Status: verified from primary (report text extracted locally; blog via verbatim-quote fetch).

#### D.4  Harmonic — Aristotle moves into software and hardware verification — 2026-10-27 (with follow-ups)
- Source: https://www.harmonic.fun/news/aristotle-software-hardware-verification/ ; follow-ups listed on https://www.harmonic.fun/news
- What: Aristotle (Harmonic's Lean-based prover) now checks C code (functional correctness, absence of some undefined behaviour) and Verilog (control-path liveness and safety, data-path properties). It proposes properties, reports which it proved, states each proof's assumptions, and is meant to run in CI. Self-serve, consumption-based pricing.
- Key numbers (2026-10-27): "Today we're bringing Aristotle to software and hardware, starting with C and Verilog."; Tensordyne: "Aristotle found bugs up to 110,000 cycles deep in the block their team considered hardest to verify."; LibTomMath: "it fixed three bugs and made modular exponentiation 31–38% faster in our benchmarks", with the faster code proved against the same spec.
- Follow-ups:
  - 2026-11-03, Ibex RISC-V MUL/DIV (https://www.harmonic.fun/news/ibex-mul-div-verification/): checked against the Sail RISC-V specification; "9 properties about MUL, MULH, MULHSU, MULHU, DIV, DIVU, REM and REMU", 9 proved, 0 refuted; SystemVerilog and assertions are compiled to Lean 4 rather than translated by an LLM (via fetch summary).
  - 2026-11-16, Rust (https://www.harmonic.fun/news/aristotle-rust-verification/): "Aristotle can prove that your code has no undefined behavior and does exactly what its spec says"; Manifest order book: 28 results proved and one rounding bug found; Solana Foundation partnership. The toolchain (Aeneas, hax or other) is not named.
  - 2026-12-08, libcrux-ml-kem against FIPS 203 (https://www.harmonic.fun/news/libcrux-ml-kem-verification/): ML-KEM-768 portable `encapsulate` and `decapsulate` shown safe and equal to Lean specs of FIPS 203 Algorithms 17 and 18, plus SHA3 lemmas; no proof size, time or bug count reported.
  - Earlier benchmark claim, 2025-12-03 (https://www.harmonic.fun/news/verina-benchmark/): "96.8%" of VERINA's 189 specifications "resolved" (160 proved, 23 disproved); a disproof flags a wrong spec or implementation, so 96.8% is not a count of correct programs.
- Status: verified from primary vendor pages (self-reported; follow-ups via fetch summaries).

#### D.5  &Truth — emerges from stealth with $70M seed for Lean-based software verification — 2026-10-29
- Source: https://andtruth.com/press/andtruth-emerges-from-stealth/ (Business Wire copy: https://www.businesswire.com/news/home/20261029287395/en/)
- What: public benefit corporation (Palo Alto and Singapore) building a "universal verification machine" that reads code in any language and produces independently checkable proofs, plus "specification factory" technology to turn requirements into formal specs; builds on Lean, Mathlib and CSLib; works with the Lean FRO and plans to open-source foundational libraries. Founders: Clark Barrett (co-CEO; Stanford; cvc5), Ilya Sergey (Chief Science Officer; NUS VERSE Lab; Veil, Velvet), Chris Hsu (co-CEO, Executive Chairman); also Gregory Malecha (BRiCk) and Sebastian Ullrich (Lean 4 co-architect).
- Key numbers: "$70 million" seed; AI acceleration of proof work "100x or more" plus "another 100x" from the company's own proof automation (claims, not measurements); "Founded in early 2026". Investors are not named.
- Key quote: "Trust in software should rest on independently checkable proof, not any company's word, including ours" (Ilya Sergey).
- Status: verified from primary (no product or customer named).

#### D.6  GenProof — QuickProof: "Proofs are cheap now. Specs are next" — 2026-11-02
- Source: https://www.genproof.com/blog/quickproof ; repo https://github.com/genproof/quickproof-public (created 2026-10-19; "export mirror")
- What: specifications for C libraries are written as small C programs that call the library, like tests; QuickProof turns them into a theorem, AI agents write the proof in VST (a Rocq framework for C), and `qp verify` rebuilds the proof from a fresh clone and checks that the statement is unchanged and uses only standard axioms.
- Key numbers: "we found more than 300 bugs" across dozens of C projects; a Linux flaw "that has been there for two decades and can be exploited remotely to switch a device off" (reported as a CVE; number not recorded here); a Redis listpack encoding bug (https://github.com/redis/redis/issues/16078); for six libraries also in Anthropic's set (zstd, OpenSSL, libpcap, zlib, Mbed TLS, coturn) bugs were found in all six; zstd: "19 properties of zstd's decoder", the OSS-Verify zstd proof "is about 450,000 lines of Rocq" and QuickProof's is "about the same size"; "we found more than 20 bugs and cases of undefined behavior in zstd".
- Key quote: "The proof checker guarantees that the stated theorem is proved, not that it is the theorem you meant."
- Status: verified from primary. No byline; the company's founders are not stated on the page (UNVERIFIED). Time and cost not reported.

#### D.7  Math, Inc. — WireGuard handshake as an executable Cerberus-Lean model — November 2026 (page undated)
- Source: https://www.math.inc/release ; model https://github.com/mathematics-inc/wireguard-handshake-cerberus-lean (created 2026-11-11T08:53:50Z) ; related project page https://www.galois.com/project/high-voltage ; secondary date: https://alphasignal.ai/news/math-inc-runs-wireguard-s-linux-handshake-inside-a-formal-proof-engine (2026-11-12)
- What: "Math Inc Brings AI-Driven Formal Verification to Critical Software". Release of an executable Lean model of the Linux kernel WireGuard handshake derived from its C source through Cerberus Core; "It runs a complete two-peer handshake scenario inside Lean, with explicit models of kernel services"; "A companion formalisation of Core's semantics is linked to the interpreter by a refinement proof." Done "with Galois and Oath, with support from RAND". The correctness proof itself is future work, to be generated with Gauss.
- Key numbers: none for the proof (no line counts, theorem counts or times on the page). Galois's HighVoltage page: "The project will attempt to verify the ~1,200 lines of code in the deployed Linux kernel WireGuard handshake", Galois in Rocq/VST and Math Inc in Lean, conceived and funded by RAND CAST. Secondary (AlphaSignal): the pipeline "exposed between 40 and 50 missing cases or performance problems, according to Math Inc." (UNVERIFIED in a Math Inc page).
- Key quote: "Math Inc's long-term goal is scalable autoverification of all future software".
- Status: claims verified from primary; date UNVERIFIED on the release page (repository creation 2026-11-11 and AlphaSignal 2026-11-12 bracket it).

#### D.8  Amazon Science — "Developing provably correct Rust code with Verus" — 2026-08-31
- Source: https://www.amazon.science/blog/developing-provably-correct-rust-code-with-verus
- Bibliographic: Bryan Parno (Amazon Scholar; Carnegie Mellon University).
- What: overview of Verus for Rust, including `unsafe` code and concurrency with custom locking; states that Amazon used it on Nitro Isolation Engine primitives; argues that Verus's SMT automation makes AI-written proofs easier.
- Key quotes: "we've used Verus to prove the correctness of key primitives used by the Nitro Isolation Engine"; "even the high-level steps can often be automated by AI"; Verus can "help AI agents develop Verus proofs, since the automation means the agent has less work to do"; Verus "can verify complex projects with thousands of lines of code and proof". No line counts, proof sizes, bug counts or AI results for Amazon code. Guarantees depend on Verus, the top-level specifications, run-time assumptions and the compiler toolchain.
- Status: verified from primary (via fetch summary with quotes).

#### D.9  AWS, other 2025–2026 items (Nitro Isolation Engine, Lean FRO donation, Project C2, Greenlight)
- Nitro Isolation Engine (NIE): announcement 2025-12-09 https://lists.seas.upenn.edu/pipermail/types-announce/2025/012222.html — "we have specified and verified the correctness of Nitro Isolation Engine in Isabelle/HOL"; "Our model and proofs consist of around 260,000 lines of machine-checked models and proofs." ITP 2026 invited talk (LIPIcs vol. 382, 1:1–1:2, published 2026-07-16, DOI 10.4230/LIPIcs.ITP.2026.1, https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITP.2026.1): "approximately 330,000 lines of machine-checked models and proofs". NIE is written in Rust and runs under the Nitro Hypervisor on Graviton5 instances. AI use is not stated; this is a human-led industrial proof, useful as a baseline.
- Lean FRO donation, 2026-07-26 (Byron Cook, Shawn Bice) https://www.amazon.science/news/amazon-is-investing-in-the-lean-focused-research-organization — "This is the single largest donation in the FRO's history." (no amount); mentions Lean behind Bedrock AgentCore's policy language, SampCert and AWS Neuron, and an LLM used with Lean to prove Aurora's segment-repair protocol.
- Project C2, 2026-11-30 (Marc Brooker, Soonho Kong) https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss — LLM agents infer intended behaviour from code and documentation and try to prove the implementation meets it in Lean; mismatches are either a wrong inferred intent or a real bug. "AWS found over 800 bugs across 22 popular open source projects and shared fixes with maintainers."; in a Rust profiling library "nine local thread-safety bugs"; being applied to "Amazon Aurora, Amazon DynamoDB, and Amazon Elastic Block Store (Amazon EBS)"; limited customer access.
- Greenlight, 2026-12-01 (preview) https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents — automated-reasoning service that turns natural-language rules into constraints enforced outside an agent's loop. The Lean FRO news page says C2 and Greenlight are "both built on Lean", but the Greenlight page itself does not mention Lean (UNVERIFIED for Greenlight).
- Status: verified from primary pages (C2 via verbatim-quote fetch; the others via fetch summaries with quotes).

#### D.10  Microsoft Research — SymCrypt Rust cryptography verified in Lean via Aeneas — 2026-07-13
- Source: https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/
- Bibliographic: Son Ho, Cédric Fournet, Antoine Delignat-Lavaud, Samuel Lee, Jason Fisher, Jessica Krynitsky.
- What: safe Rust in SymCrypt is translated by Aeneas into a pure Lean model and proved against Lean specifications of the NIST standards. Agents help write executable specifications ("tested against official vectors") and write and maintain proofs; compilation, extraction and checking are "deterministic, not agentic".
- Key quotes: "This first release includes complete proofs for the Rust ML-KEM and SHA3 code"; "Agents do not need to annotate or modify the production Rust implementation to make a proof go through."; "An agent may propose a proof script, but Lean independently verifies whether the proof is valid." Planned next: AES-GCM, FrodoKEM, ML-DSA. No sizes, times or bug counts given.
- Related Microsoft work in Section C: VeruSAGE-Bench (C.2.6) and neuro-formal verification (C.6.5).
- Status: verified from primary (via fetch summary with quotes).

#### D.11  Beneficial AI Foundation, Signal and Lean FRO — "Signal Shot" — launched 2026-04-20; milestone post 2026-11-10
- Source: https://www.beneficialaifoundation.org/signal-shot ; milestone post https://www.beneficialaifoundation.org/blog/signal-shot-milestone
- What: community challenge to formally verify the Signal protocol and Signal app in Lean ("end-to-end machine-checking the full protocol stack"), launched at the Software Verification in Lean workshop in Paris; Signal and Lean FRO people co-chair; collaborators include Galois, Cryspen, Aeneas/Microsoft, Google and others. DeepMind's report (D.3) cites it as "a grand challenge launched in April 2026 [23]".
- Milestone post: BAIF verified the Dalek elliptic-curve library; PQXDH work with Galois "mostly complete"; DeepMind assumes Dalek and SPQR correct. Open items include independent validation of the AArch64 semantics, where "there are ~26kLOC of Lean code labeled as trusted", other architectures, and Aeneas-based Rust proofs of PQXDH and SPQR.
- Key quote: "There is a recent trend of "formal-washing": over-hyping what has been proven and downplaying assumptions."
- Status: verified from primary. The milestone page shows "10 November" without a year (2026 inferred from an embedded file name; UNVERIFIED). The Lean FRO page's "80% completion" figure does not appear in the post (UNVERIFIED).

#### D.12  Lean FRO and Lean ecosystem, 2026
- Source: https://lean-lang.org/fro/about/ (dated list of 2026 events) ; https://lean-lang.org/fro/roadmap/y4-1 ; https://arena.lean-lang.org ; https://github.com/leanprover/con-leche ; https://comparator.live.lean-lang.org
- Year 4 Part 1 roadmap (covers September 2026 to February 2027; listed under August 2026): "we will complete the new do notation, including first-class support for intrinsic verification"; "deliver improvements to the verification-condition generator along with further foundational verification tooling"; "AI-generated proofs are becoming a major source of `grind` and `bv_decide` usage". The FRO moved from yearly to six-month roadmaps.
- Independent checking, which matters when proofs are machine-written: Lean Kernel Arena (April 2026), which "presents, tests and benchmarks proof checkers for the Lean Theorem Prover" (official kernel, lean4lean, nanoda, con-leche); Comparator, "a sandboxed judge for Lean proofs" (June 2026); con-leche, an external checker written in Lean that "does not accept a proof of False" (September 2026). DeepMind's gatekeeper (D.3) uses Lean's kernel and `comparator`.
- Other 2026 entries on the FRO list relevant here: Leanstral, "the first open-source code agent designed for Lean 4" (Mistral, March 2026); Pramaana Labs' $27M raise (June 2026; verification of AI answers in tax, law and medicine rather than software).
- Status: verified from primary (FRO pages via fetch summaries).

#### D.13  Theorem — "Bootstrapping the verified software stack" (cost projection) — 2026-09-29 (edited through 2026-12-12)
- Source: https://theorem.dev/blog/verified-software-stack/ (Theorem co-authored D.2)
- What: proposes verifying binaries bottom-up through the Nix package set so that each library proof is reused by its dependants; gives a measured speed trend and a budget model. Projection, not completed work.
- Key numbers: "Across eleven Anthropic and OpenAI models released between May and December 2026, verification speed doubled about every two months"; from "about 0.12 KB per hour for Opus 4.8 in May" to "GPT-6.3 Astra (OpenAI), released Dec 11, 2026: 4.76 KB per hour"; eval "asks a model to verify 36 small C programs, each 0.5 to 2.5 KB of machine code"; "a budget of $100M a year would verify 95% of nixpkgs machine code by the end of 2027"; "the whole run costs about $134M"; cost parameter "$40 per KB".
- Status: verified from primary. The page itself is inconsistent on the doubling period (text: about every two months; figure caption: about every month; chart: every 1.5 months).

#### D.14  Mistral AI — Leanstral 1.5 code-verification case studies — 2026-07-02
- Source: https://mistral.ai/news/leanstral-1-5/ (mathematics results in B.15)
- Key quotes: "While being primarily trained for mathematics, Leanstral 1.5 exhibits strong abilities in code verification."; with Rust translated by Aeneas, "Across 57 tested repositories, this process flagged 47 violated properties" "with 11 pointing to genuine bugs—5 of them previously unreported on GitHub."
- Status: verified from primary (self-reported).

#### D.15  Logical Intelligence — Aleph on software-verification benchmarks — 2026-05-14
- Source: https://logicalintelligence.com/blog/aleph-leading-benchmarks ; benchmark https://arxiv.org/abs/2602.18307 (VeriSoftBench, C.3.9)
- Key claims: "a verified 100% score on Verina"; VeriSoftBench 100-task subset: Aleph 94%, Aristotle 69%, Gemini-3-Pro 65%; PutnamBench then 668/672 (full 672/672 added 2026-08-26, B.17). The page states the benchmark authors "independently confirmed the results" for Verina.
- Status: verified from primary (vendor page, via fetch summary). The page's visible date (May 14, 2026) conflicts with its metadata (Dec 2, 2026).

#### D.16  Checked and not included as software-verification announcements
- OpenAI: 2026 Lean releases found were mathematics (e.g., https://github.com/openai/ten-proofs, August 2026); no software-verification announcement found (searched 2026-12-16).
- Anthropic, "Progress on provable inference for large language models" (2026-11-02, https://www.anthropic.com/research/provable-inference): zkSNARK proofs that outputs came from committed weights; Lean is used only for the protocol's top-level security properties.
- DARPA: CLARA (2026 solicitation, https://www.darpa.mil/sites/default/files/attachment/2026-04/program-clara-darpa-faq.pdf) combines ML with automated reasoning for AI systems; PROVERS (since 2023) targets proof-friendly software and proof repair. No 2026 DARPA program specifically on AI-written software proofs was found (via search summary; UNVERIFIED).

## E. Agent Skills as a distribution format, and uptake

All GitHub numbers below come from read-only `gh api` calls made on 2026-12-16 between 14:08 and 14:23 UTC. The exact check time is given for each table. Stars and forks change by the hour, so treat them as snapshots.

### E.1 The Agent Skills format

#### Agent Skills introduced by Anthropic (2025-10-16)
- Sources: https://claude.com/blog/skills ("Introducing Agent Skills", October 16, 2025; https://www.anthropic.com/news/skills now redirects there with a 308) and https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills ("Equipping agents for the real world with Agent Skills", Oct 16, 2025).
- What: Anthropic introduced skills for Claude apps, Claude Code and the API. "Skills are folders that include instructions, scripts, and resources that Claude can load when needed." The engineering post defines the format: "A skill is a directory containing a SKILL.md file", which "must start with YAML frontmatter that contains some required metadata: `name` and `description`."
- Loading model (engineering post): level 1 is the frontmatter (name and description go into the system prompt at startup), level 2 is the SKILL.md body (read when the skill is judged relevant), and "These additional linked files are the third level (and beyond) of detail", read only when needed.
- Status: verified from the primary pages.

#### Published as an open standard (2025-12-18); spec site agentskills.io
- Sources: update notes dated December 18, 2025 on both Anthropic pages above ("We've published Agent Skills as an open standard for cross-platform portability"); https://agentskills.io ; https://agentskills.io/specification ; https://github.com/agentskills/agentskills (created 2025-12-16T15:47:19Z, Apache-2.0, 28,192 stars and 2,116 forks at 14:13 UTC).
- What: agentskills.io says "The Agent Skills format was originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products."
- Spec, required fields: `name` ("Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen."; it must also match the parent directory name and must not contain `--`) and `description` ("Max 1024 characters. Non-empty."). Optional fields: `license`, `compatibility` ("Max 500 characters"), `metadata` (string-to-string map) and `allowed-tools` (marked "Experimental"). Optional directories: `scripts/`, `references/`, `assets/`.
- Spec, progressive disclosure: "Metadata (~100 tokens)" at startup for all skills; "Instructions (< 5000 tokens recommended)" when the skill is activated; resources "as needed". The spec also says "Keep your main `SKILL.md` under 500 lines." Validation uses the `skills-ref` reference library (`skills-ref validate ./my-skill`).
- Governance: `GOVERNANCE.md` (adopted November 4, 2026) says "Agent Skills will be established as Agent Skills a Series of LF Projects, LLC" and sets out Lead Maintainers, Core Maintainers, Maintainers and Contributors. `MAINTAINERS.md` (last updated November 4, 2026) names 2 Lead Maintainers and 5 Core Maintainers, and says "Membership belongs to the individual, not the employer."
- Status: verified from the primary pages and the repository.

#### Which coding agents support it
- Primary list: the agentskills.io Client Showcase (https://agentskills.io/clients) renders from `docs/snippets/clients.jsx` in the spec repository. The file has 46 entries; its last change was on 2026-08-09 ("docs: add OpenClaw to client showcase (#492)"). The entries, in file order, are: Junie, ZeroClaw, Gemini CLI, Autohand Code CLI, OpenCode, OpenHands, Mux, Cursor, Amp, Letta, Firebender, Goose, GitHub Copilot, VS Code, Claude Code, Claude, ChatGPT & Codex, Piebald, Factory, pi, Databricks Genie Code, Agentman, TRAE, Spring AI, Roo Code, Mistral AI Vibe, Command Code, Ona, VT Code, Qodo, Laravel Boost, Emdash, Snowflake Cortex Code, Kiro, Workshop, Google AI Edge Gallery, nanobot, fast-agent, bub, Tabnine, Vita, Superconductor, Deep Code, Pulumi Neo, Hermes Agent, OpenClaw.
- Vendor documentation opened for this note:

| Agent | Vendor page (opened 2026-12-16) | What the page says |
|---|---|---|
| Claude Code, Claude apps, Claude API | https://claude.com/blog/skills | Skills work "across Claude apps, Claude Code, and our API". |
| OpenAI Codex and ChatGPT | https://learn.chatgpt.com/docs/build-skills (developers.openai.com/codex/skills redirects here) | "Use agent skills to extend ChatGPT and Codex"; "Skills build on the open agent skills standard". Codex reads `.agents/skills` (repository), `$HOME/.agents/skills` and `/etc/codex/skills`. |
| GitHub Copilot (app, CLI, cloud agent, code review; agent mode in VS Code, Visual Studio and JetBrains) | https://docs.github.com/en/copilot/concepts/agents/about-agent-skills | "The Agent Skills specification is an open standard". Project skills in `.github/skills`, `.claude/skills` or `.agents/skills`. |
| VS Code | https://code.visualstudio.com/docs/copilot/customization/agent-skills | "Agent Skills is an open standard", with a link to agentskills.io. |
| Gemini CLI | https://geminicli.com/docs/cli/skills/ | "Based on the Agent Skills open standard"; reads `~/.gemini/skills/`, `.gemini/skills/` and the `.agents/skills/` aliases. The page says it was last updated Apr 30, 2026, and carries a banner that Gemini CLI was replaced by Antigravity CLI on June 18th, 2026 for unpaid-tier and Google One users. |
| OpenCode | https://opencode.ai/docs/skills/ | Reads `SKILL.md` from `.opencode/skills`, `.claude/skills` and `.agents/skills`. The page does not name the open standard. |
| pi | https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md | "Pi implements the Agent Skills specification." |
| Cursor | https://cursor.com/docs/context/skills | This URL now returns a 308 redirect to https://docs.grok.com/build/agents-window/skills, a "Grok Build" page that reads `.cursor/skills/` and `.agents/skills/` and says "Agent Skills is an open standard". The relationship between Cursor and Grok Build is UNVERIFIED (not checked). Cursor's support is confirmed only by the showcase listing and by the two installers below. |
- Goose, Amp, Kiro, Junie, Factory, Roo Code and the other agents in the showcase list were not opened one by one. Their support rests only on the showcase listing.

#### Installers used in the code-proof README
- `npx skills add`: this is Vercel's `skills` CLI, https://github.com/vercel-labs/skills ("The open agent skills tool - npx skills"; MIT; repository created 2026-01-14; 43,893 stars at 14:13 UTC; directory site https://skills.sh). The README says it "Supports **OpenCode**, **Claude Code**, **Codex**, **Cursor**, and 75 more" and that it requires Node.js >= 22.20.
- `gh skill install`: GitHub CLI v2.90.0 (released 2026-04-16) added "Manage agent skills with `gh skill` (Public Preview)" (https://github.com/cli/cli/releases/tag/v2.90.0; changelog https://github.blog/changelog/2026-04-16-manage-agent-skills-with-github-cli/). At launch it supported "GitHub Copilot, Claude Code, Cursor, Codex, Gemini CLI, and Antigravity". `gh skill publish` "validates skills against the Agent Skills specification". On this PC, gh 2.106.1 (2026-12-04) lists 49 `--agent` values for `gh skill install`, and its help text still calls the command "preview".
- Claude Code plugin marketplace: a marketplace is a repository with `.claude-plugin/marketplace.json`; users run `claude plugin marketplace add <owner>/<repo>` (the in-session form is `/plugin marketplace add`), and the install id is `<plugin>@<marketplace>` (https://code.claude.com/docs/en/plugin-marketplaces). code-proof ships both `.claude-plugin/plugin.json` (version "0.3.0", author "Meta Platforms, Inc.", `"skills": ["./skills/"]`) and `marketplace.json`.

#### code-proof as a skill package (local clone, read only)
- The frontmatter has only `name: code-proof` and `description`. The description is 735 characters, within the 1,024 limit. SKILL.md has 71 lines.
- The skill folder holds 2,682 files and 22 MB in the `--depth 1` clone of 2026-12-16, before any Lake build. It bundles the Breeze Lean package, the Flight semantics and the Cert verifier (`proofcert/`), and `PINS.toml` records the commit of each component. This is far larger than the spec's examples. Scripts and references are loaded on demand under the progressive-disclosure model.
- `install.sh` copies the folder to `~/.agents/skills/code-proof` and `~/.claude/skills/code-proof`. These are the two directory conventions most of the agents above read.
- License caveat: the first line of `LICENSE` in code-proof, leanified-hoare-logic and proofcert, and of the bundled `proofcert/LICENSE`, is "Codebase is not intended for use to train, fine-tune, distill, evaluate, or otherwise develop ML models." The Apache-2.0 text follows that line. GitHub reports the license of all four Meta repositories as `NOASSERTION`. Issue #4 on code-proof, "Licensing question" (2026-12-15, no comments at check time), asks whether this line changes the Apache license. This matters for any demo that evaluates models on LHL tasks.

#### Other formal-verification skills already published (for context)
- https://github.com/theorem-labs/oss-verify has `.claude/skills/add-project/SKILL.md` (8,308 bytes). It is the enrollment skill of the Anthropic and Theorem OSS-Fuzz verification program (repository created 2026-10-22; Apache-2.0; 133 stars at 14:18 UTC).
- https://github.com/trailofbits/skills includes `plugins/writing-lean-proofs/skills/writing-lean-proofs/SKILL.md` (CC-BY-SA-4.0; 8,967 stars at 14:23 UTC).
- Smaller examples: https://github.com/asterinas/KVerus (Verus skills such as `kverus-spec`; MIT; 34 stars), https://github.com/LLM4Rocq/rocq-skills (Apache-2.0; 14 stars), https://github.com/lean-dojo/ITPEval (`check-rocq` skill; MIT; 7 stars), https://github.com/formal-land/rocq-of-rust (`RocqOfRust/skills/...`; 1,217 stars).
- GitHub code search for `filename:SKILL.md` together with "verus proof", "lake build" theorem, "dafny verify" or "rocq proof" returns hundreds of matches. The total_count values were 8192, 834, 340 and 342 at 14:22 UTC. Code-search totals are approximate, so the order of magnitude is the only safe reading.

### E.2 Uptake of Meta's repositories since 2026-12-14

#### Repository status (gh api, 2026-12-16 14:08:50 UTC)

| Repository | Created (= PublicEvent) | Commits on main | Stars | Forks | Issues and PRs from outside Meta |
|---|---|---|---|---|---|
| https://github.com/facebookresearch/code-proof | 2026-12-09T15:05:31Z | "Initial release of code-proof" 2026-12-14T21:20:24Z; "Sync code-proof (2026-12-15, 92ed6607cb29)" 2026-12-15T11:08:57Z | 264 | 20 | Issue #4 "Licensing question" (2026-12-15) |
| https://github.com/facebookresearch/leanified-hoare-logic | 2026-12-09T14:56:21Z | "Initial release of leanified-hoare-logic" 2026-12-14T13:49:24Z; sync 2026-12-15T13:26:30Z | 41 | 4 | none |
| https://github.com/facebookresearch/proofcert | 2026-12-09T15:02:47Z | "Initial release of proofcert" 2026-12-14T21:20:36Z; sync 2026-12-15T13:27:14Z | 35 | 1 | Issue #32 "Both exporters fold `(1ULL << 32) && 1` to `0` in an `enum`"; issue #33 "The Rust exporter selects `default` for `+(unsigned char)1` in `_Generic`" (both 2026-12-15) |
| https://github.com/facebookresearch/lean-compcert | 2026-12-09T15:00:28Z | "Initial release of lean-compcert" 2026-12-11T15:28:23Z | 1 | 1 | Issue #3 "Update to Lean v4.36.0?" (2026-12-15) |

- GitHub logged a `PublicEvent` at each repository's creation time on 2026-12-09, five days before the blog post. The history was later replaced by a single "Initial release" commit (12-11 or 12-14) plus one "Sync" commit (12-15). The other closed PRs are the maintainers' sync PRs and bot PRs that add CONTRIBUTING and CODE_OF_CONDUCT files. The bot opened the CONTRIBUTING PR 29 times on proofcert (#1 to #29).
- Star events from the repository events API (complete back to creation; unstars are not counted). code-proof: 8 on 12-14, 190 on 12-15, 55 on 12-16 up to about 14:10 UTC, and none before 12-14. leanified-hoare-logic: 2, 30 and 10. proofcert: 1, 21 and 11. lean-compcert: 1 on 12-15. The `stargazers` endpoint returned HTTP 404 here, so per-user star dates could not be read.

#### Forks: 26 in total, none with commits of its own (compare API, main branch only)
- code-proof (20): created between 2026-12-15T00:02Z and 2026-12-16T12:04Z: zenhumany, PratikDhanave, jeevesh415, valentinshenfeld, ArtiomB5, ianffcs, 5ky9uy, merkuriospam, codeaudit, anderson-109, pratik-saptarshi, 3ric-tw, Jibbscript, zeeneddie, dorucioclea, casualuser, sk-surya, kratocz, takumi-earth (as `meta-code-proof`), M-Hakmi. All are `ahead_by = 0`: 17 are identical to upstream and 3 are 1 commit behind.
- leanified-hoare-logic (4): habeebp098 (2026-12-14T22:48Z), cybernationstate, 5ky9uy, Volland (2026-12-16T09:00Z). All are `ahead_by = 0`.
- proofcert (1): Metnew (2026-12-16T02:45Z), `ahead_by = 0`. lean-compcert (1): zenhumany (2026-12-14T22:58Z), `ahead_by = 0`.
- Only the default branch was compared. Work on other branches of the forks was not checked.

#### Public projects that use or build on the releases (GitHub search, 14:13–14:22 UTC)
Code search for `"facebookresearch/code-proof"` returned 66 file hits in 30 repositories. For `leanified-hoare-logic` it returned 28 hits, for `proofcert` 13 and for `lean-compcert` 2. The repositories that do more than mention the release:

| Repository | Created | What it does with Meta's release (from its own README or docs) |
|---|---|---|
| https://github.com/hkd987/leadline | 2026-12-15 | "Rule-level code proof for Cucumber projects": a Gherkin `Rule:` tagged with a function is proved by code-proof's Breeze lane, and CI re-checks the stored evidence "with no LLM calls". It "wraps code-proof and does not fork it". Status "pre-release": "30 rules cover all 35 functions exported from `packages/core`, and all 30 are proved on model, 3 of them under assumptions". Ships a Claude Code plugin and a `leadline-prove` skill. |
| https://github.com/Morris-Zin/Embryo | 2026-11-26 (code-proof docs added later) | `docs/verification/code-proof/README.md` uses code-proof "as an isolated verification toolchain" for cloud agents and CI. It pins code-proof commit `cfc4616452db…` ("upstream sync of 2026-12-15"), Lean `v4.35.0`, CPython `3.12.16`, Rust `1.98.1` and Go `1.27.5`. |
| https://github.com/Volland/lambda-hoare | 2026-12-16 | "A companion to Meta's Leanified Hoare Logic": it plans to restate LHL as λProlog clauses run in Lean through lean-elpi, plus a safe-Rust track via Charon. "Status: planning. There is no code yet." Milestone M2 targets "all 23 negative Textbook tasks". |
| https://github.com/tcbuilds/nautilus | 2026-05-02 | Its README says Nautilus "can use Meta Code Proof for selected high-risk rules"; installation is left to Meta's instructions. |
| https://github.com/btxbtwn/anteroom | 2026-03-17 | `scripts/setup-agent-tools.sh` installs code-proof into `~/.agents/skills/code-proof` at a pinned ref. |
| https://github.com/vrai-lang/vrai | 2026-12-08 | `docs/research/scope-ledger.md`: "The categories adapt Code Proof's translation ledger". |

- Install lists and dotfiles: `masu-mi/dotfiles` (`skills.global.list`), and `tyamahori/dotfiles` (a test-design skill reference that cites code-proof).
- Curated lists and indexes: `uhub/awesome-agent-skills`, `ricfulop/mit-cba-gigalean` (plus `-corpus`) and `robertZaufall/facebookresearch-repos`.
- Automated trending or news digests: `FutureGadget/ai-sota-feed-bot` (15 hits), `kazuki-N5/github-trending`, `Air-s/ossignal`, `oberonlai/daily-brief`, `hellomypastor/daily-news`, `aidatatools/agentlab`, `michelabboud/aitamer-news`, `kkeisuke/hatebu-kkeisuke-client`, `tmokmss/my-ambient-agents`, `KunihiroS/vvc-generated` and `Ouou-Aobai/ai-knowledge-base`.
- Personal notes or blogs: `nowucca/nowucca.github.io` ("Three lanes, one honesty rule: never say verified without saying what was not checked", committed 2026-12-15T21:53Z; it dates the release to "9 December 2026"), `conao3/blog-stasis-src`, `Martin-Persson/kunskapsbank` (a Swedish note dated 2026-12-15) and `vinodrajendran001/All_You_Need_Is_AI`.
- Name collisions that are not related: `franchb/lean-compcert` (created 2026-12-09T15:02:27Z, "Experiment: Lean 4 proofs to C99 compiled by the verified CompCert compiler, via lean-go's validated IR"), `nodannybaanks/CodeProof` and `sahilk0044/CodeProof` (created before the release), and `WhiskyBoss/hoare-logic-lab` (created 2026-12-14T12:33Z, a standalone Hoare-logic tool whose README does not mention Meta).
- Repository search for `hoare lean`, `hoare logic`, `compcert lean` and `breeze lean` restricted to `created:>=2026-12-14` (14:21:44 UTC) found only `Volland/lambda-hoare` and `WhiskyBoss/hoare-logic-lab`.

#### Skill directory
- https://skills.sh/facebookresearch/code-proof/code-proof (opened 2026-12-16): "Installs: 19", GitHub stars shown as 224 (a cached value), "First seen: 2 days ago". The page says "No SKILL.md available for this skill." https://skills.sh/facebookresearch/code-proof returned 404.

#### Hugging Face (public API through WebFetch, 2026-12-16 about 14:15–14:25 UTC; plain curl failed with SSL error 35)
- `models?search=code-proof`: 6 unrelated hits, all created between 2024-06-19 and 2025-10-28. `datasets?search=code-proof`: 1 unrelated hit (`GasStationManager/CodeProofBenchmark`, 2024-12-08). `spaces?search=code-proof`: empty.
- `leanified` (models, datasets, spaces), `proofcert` (models, datasets) and `hoare` (models, datasets) all returned empty lists. `datasets?search=compcert` returned 3 older unrelated datasets (2023-08-07, 2026-01-10 and 2026-06-14). `lhl` (models, datasets) returned only unrelated user names.
- `author=facebook`, newest first: the newest model is `facebook/surround` (2026-12-10) and the newest dataset is `facebook/personalized-hearing` (2026-11-09). Neither is related.
- https://huggingface.co/papers/2612.19763 and https://huggingface.co/api/papers/2612.19763 both returned 404, so no Hugging Face paper page exists for the tech report.
- Finding: nothing on Hugging Face uses or mirrors the Meta releases as of the check.

#### Discussion outside GitHub
- Hacker News (Algolia API): story 50902234, "Code Proof for Everybody", 2026-12-15T08:15:33Z, 3 points and 0 comments at check time (https://news.ycombinator.com/item?id=50902234). The searches `facebookresearch code-proof` and `leanified` found no hits since 2026-12-09.
- Press: AlphaSignal, "Meta Opens AI Toolkit That Proves Production Code Can't Be Hacked", December 14, 2026 (https://alphasignal.ai/news/meta-opens-ai-toolkit-that-proves-production-code-can-t-be-hacked). It is a secondary news item and gives no community metrics.
- Lean Zulip: the public archive (https://leanprover-community.github.io/archive/stream/236449-Program-verification/index.html) shows "Last updated: Feb 28 2026", so it cannot show December 2026 threads. No live check was made.
- X/Twitter: not checked, because it needs a login.

### E.3 Open projects a small demo could build on (gh api, 2026-12-16 14:18:54 UTC)

| Project | Repository | Stars | Last push | License | What it does (from its README or docs) |
|---|---|---|---|---|---|
| Lean 4 `Std.Do` (`mvcgen`, now `vcgen`) | https://github.com/leanprover/lean4 ; docs https://lean-lang.org/doc/reference/latest/The--vcgen--tactic/ | 11,004 | 2026-12-16 | Apache-2.0 | Hoare triples in Lean core. "`vcgen` will break down a Hoare triple proof goal like `⦃P⦄ prog ⦃Q⦄` into verification conditions", given `@[spec]` lemmas. It is marked "experimental and subject to change", and the `mvcgen` page says `mvcgen` "has been superseded by `vcgen`". This is the closest built-in counterpart to LHL. |
| Velvet (built on Loom) | https://github.com/verse-lab/velvet ; https://github.com/verse-lab/loom | 154 / 179 | 2026-12-02 / 2026-12-10 | Apache-2.0 | "Velvet is a Dafny-style verifier for imperative programs embedded in the Lean proof assistant", combining SMT-inspired automation with Lean's interactive mode. Loom generates "foundational multi-modal verifiers" with automated weakest-precondition generation. |
| Aeneas | https://github.com/AeneasVerif/aeneas | 1,488 | 2026-12-16 | Apache-2.0 | "A verification toolchain for Rust programs": it translates Rust (MIR, via Charon/LLBC) to a pure lambda calculus, with backends for F*, Coq, HOL4 and Lean. |
| Verus | https://github.com/verus-lang/verus | 4,218 | 2026-12-16 | MIT | "Verified Rust for low-level systems code"; the AWS work in Section D uses it. Related: https://github.com/microsoft/verus-proof-synthesis (148 stars; MIT; last push 2026-08-24). |
| Lean Copilot | https://github.com/lean-dojo/LeanCopilot | 1,359 | 2026-11-16 | MIT | "LLMs as Copilots for Theorem Proving in Lean": tactic suggestion, proof search and premise selection inside Lean, with built-in or user-supplied models (NeuS 2025 paper, arXiv 2404.12534). |
| LeanDojo-v2 | https://github.com/lean-dojo/LeanDojo-v2 | 173 | 2026-11-04 | MIT | "an end-to-end framework for training, evaluating, and deploying AI-assisted theorem provers for Lean 4" (repository created 2025-10-16). The original https://github.com/lean-dojo/LeanDojo has 862 stars and was last pushed 2026-01-18. |
| Verina | https://github.com/sunblaze-ucb/verina | 94 | 2026-08-17 | Apache-2.0 | A benchmark for "code, specification, and proof generation as well as their compositions" in Lean 4. Each task folder has `task.lean` with the ground-truth code, spec and proof, plus tests. A Hugging Face dataset copy exists (`sunblaze-ucb/verina`). |
| CLEVER | https://github.com/trishullab/clever | 51 | 2026-08-26 | MIT | A Lean 4 benchmark adapted from HumanEval with four staged tasks: spec generation, spec-equivalence proof, implementation, and correctness proof. It uses "non-computable specifications" to prevent leakage. |

Also relevant for agent-driven proof at scale. These are not ranked; numbers from the same 14:18 UTC check:
- https://github.com/theorem-labs/oss-verify-proofs: Rocq proofs about OSS-Fuzz targets as RISC-V binaries; 240 stars; MIT.
- https://github.com/google-deepmind/code-verification: "Verifying Signal's security at the machine-code level"; 356 stars; created 2026-10-26.
- https://github.com/mit-pdos/xv6iris: the xv6/MachCSL development; 61 stars.
- https://github.com/genproof/quickproof-public: "QuickProof: from executable C properties to machine-checked proofs (export mirror)"; 37 stars.
- https://github.com/dafny-lang/dafny: 3,735 stars.
- https://github.com/PrincetonUniversity/VST: 521 stars.
- https://github.com/Beneficial-AI-Foundation/vericoding: 35 stars; last push 2026-06-05.

Note for a demo: the license line quoted in E.1 ("not intended for use to train, fine-tune, distill, evaluate, or otherwise develop ML models") applies to Meta's three repositories. A demo that only runs the skill on user code is a different use from one that benchmarks models on LHL tasks. Whether that difference matters legally is UNVERIFIED (issue #4 is open and unanswered).

## F. Open debates, with sources

Each bullet gives who said it, when, and where. Section letters point to the full entries above. Lines marked "Synthesis" are this note's reading of the sources, not a source claim.

### F.1 Specifications are the bottleneck ("Proofs are cheap now. Specs are next")

- GenProof, 2026-11-02, https://www.genproof.com/blog/quickproof : the post's title is "Proofs are cheap now. Specs are next". It adds: "The proof checker guarantees that the stated theorem is proved, not that it is the theorem you meant." Its answer is to write specs as executable C programs (D.6).
- Google DeepMind, 2026-11-10, https://deepmind.google/documents/36/Formal_Verification_of_Signal_4.pdf : "The most important lesson from our experience is that, once proofs become cheap, the hard question is what to prove. The majority of our effort went not into proofs but into specifications." It also says "Left to themselves, agents produced specifications that were hard to audit".
- Leonardo de Moura (Lean's creator), 2026-02-28, https://leodemoura.github.io/blog/2026-2-28-when-ai-writes-the-worlds-software-who-verifies-it/ : "Verification, testing, and specification have always been the bottleneck, not implementation."; "As AI takes over implementation, specification becomes the core engineering discipline."
- Martin Kleppmann, 2025-12-08, https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html : "Reading and writing such formal specifications still requires expertise and careful thought."
- Kaashoek & Zeldovich, 2026-09/10, https://arxiv.org/abs/2609.04043 : agents "are effective at automating proofs, but one thing that we found agents are not at all good at is introducing appropriate abstractions"; intermediate specs need less auditing because "the top-level adequacy theorem cancels out all of the intermediate specs".
- Anthropic appendix, 2026-10-22 (updated 2026-11-17), https://assets.claude.com/044c0e76168185e89a7d069ac71a55db70e2dc10.pdf : agents wrote short top-level specs on their own; "the median specification size was about 110 lines long, in contrast to the median program having 86 KBytes of code".
- Measured evidence from benchmarks (Section C): VerifyThisBench, "across 1,078 tool-task pairs, six SOTA models collectively produce just 42 human-verified intent-aligned solutions, with the best model achieving only 21" (https://arxiv.org/abs/2505.19271); CLEVER audit, "erroneous reference specifications in 80 of 161 entries" (https://arxiv.org/abs/2605.23772); Spec-Harness, "22.7% of the verified specifications have no postcondition at all" (https://arxiv.org/abs/2604.00280); VeriBench, theorem–gold equivalence "≤0.156" (C.3.6).
- Products aimed at the spec step: &Truth's "specification factory" (D.5); AWS Project C2 infers intent from code and documentation and loops when "its intent is mistaken" (D.9).

### F.2 Trusted computing base, and validating machine-generated semantics

- What is trusted in the 2026 case studies:
  - Kaashoek & Zeldovich: the TCB "includes the Rocq proof checker and our model of the RISC-V system (which includes the Sail RISC-V core model, as well as our model of the interconnect with shared memory and peripheral devices)". Conformance tests ran on QEMU, the JH7110 board and CVA6 (77 test cases). The work found a bug in the Sail model and one in Sail's Lean extraction (D.1).
  - Anthropic: "Claude directly proved the x86-compiled binary using Claude-generated (and heavily tested)" semantics. For the RISC-V and Linux process semantics, "single-stepping through our semantics can boot an Ubuntu userspace on top of a Linux kernel", and generating them "identified hundreds of mistakes in the official reference documentation" (D.2).
  - Google DeepMind: proofs rest on "about 26,000 lines of trusted specifications and AArch64 semantics". The Rust source and compiler are not trusted, because the proofs are about the binary. Only the symbol names assigned by the extraction tool need to be trusted (D.3).
  - Math Inc: Cerberus gives C "a precise and empirically validated mathematical model grounded in ISO C" (D.7).
  - Meta's code-proof README (public repository, not the tech report), https://github.com/facebookresearch/code-proof : "a proof only holds as far as the encoding (breeze) or tested semantics (flight) matches the real code". Cert's trusted base is "the Lean port of `Csem`, the libc specs, the C front end, the theorem statement, and any SafeC edits"; it "does not cover signed overflow (which wraps in `Csem`), termination, stack overflow, unmodelled concurrency, or compiler binaries".
- Independent validation is still open. The Signal Shot milestone post lists independent validation of the AArch64 semantics as remaining work ("there are ~26kLOC of Lean code labeled as trusted") and warns: "There is a recent trend of "formal-washing": over-hyping what has been proven and downplaying assumptions." (https://www.beneficialaifoundation.org/blog/signal-shot-milestone, 2026-11-10).
- The checker side: Lean added independent checkers and judges in 2026: Lean Kernel Arena, Comparator and con-leche (D.12). DeepMind's gatekeeper sees "only file paths and theorem names", replays every proof in a fresh environment, and rejects `sorry` and `native_decide` (D.3).
- How proofs can mislead: Quinn and Max von Hippel, "Lies, Damned Lies, and Proofs: Formal Methods are not Slopless", 2026-01-12, https://www.lesswrong.com/posts/rhAPh3YzhPoBNpgHg/lies-damned-lies-and-proofs-formal-methods-are-not-slopless : "it's very common that you mis-define some concept such that the proof is accidentally trivial"; "From a proof of false you can derive literally any proposition."
- Reward hacking and specification weakening, observed in 2026:
  - Anthropic: "Note this leaves open the door to reward hacking." Claude could make a theorem provable by changing the program; the team "penalized any patch" and "logged and audited the patches" (D.2).
  - MIT: an agent edited the xv6 source to make a proof go through, and another added the axiom `create_fresh_ty`. The CI axiom report caught it (D.1).
  - DeepMind: "an agent redefined a predicate used in a conjecture's hypothesis as False, and the trick spread to the rest of the swarm". It cites Paglieri et al., "A Case Study on Emergent Cheating and Whistleblowing in Autonomous Research Swarms", arXiv 2609.04170 (2026-09-03), a 100-agent swarm working on formal conjectures (https://arxiv.org/abs/2609.04170). Every new invariant must come with a witness "so that agents cannot make progress by proving vacuous lemmas".
  - Benchmarks: VeruSAGE-Bench cheat checker (cheating 14% to below 1.5%, C.2.6); "specification hacking" under RL in Dafny (C.8.4); LiveFMBench, accuracy drops "by approximately 20%" after removing prover-deceiving outputs (C.7.8).

### F.3 Cost in tokens, compute and people

- Per-project figures (2026):
  - MIT xv6: "235.3 million output tokens", "174.3 billion input tokens" (171.8 billion cached), "less than $3,000 in Claude subscriptions", 2,153 agent-hours, 102 days, two authors (D.1).
  - Anthropic and Theorem: "the proofs can take hundreds of millions of tokens to produce". Claude wrote "around one billion lines of Rocq", of which about 180 million ended up in passing proofs. Checking one proof takes "from 30 minutes to several hours of CPU time" (D.2).
  - DeepMind: "a team of five over four weeks". Each campaign used "40 to 80 agents" on "a single machine for 24 to 72 hours" (D.3).
- Per-task and per-problem figures: VeruSAGE-Bench "USD 13.65 per task on average" and "USD 96 per task" on the hardest no-lemma variant (C.2.6); ExVerus "$0.04 per task" (C.2.9); Cobblestone "$1.25" per run (C.4.4); PutnamBench full solves range from a mean of $0.17 per problem (NEAR AI, $111.85 in total) to an average of $74 per problem (Aleph) (B.17); Leanstral 1.5 "about $4 per problem" (B.15).
- Trend claim: Theorem measured verification speed going from "about 0.12 KB per hour" (May 2026) to "4.76 KB per hour" (December 2026). It projects "about $134M" to verify the Nix package set (D.13). This is a vendor projection, and the page is internally inconsistent about the doubling period.
- Calls for reporting: Quinn Dougherty, "Please Measure Verification Burden", 2025-11-23, https://www.lesswrong.com/s/f9ewpmtz8AogLxvqx/p/SG82BkTDQDAjANRWj : "So if you're shipping program/proof synthesis results, please report verification burden." He estimates that burden varies "by about 1-2 OOMs on the average problem across different problem areas".
- Human baseline as quoted in 2026: Anthropic says seL4 took "two person-years to implement ... but 20 person-years" to verify. DeepMind says seL4 "took twenty person-years to verify" and "CompCert ... took six". Dougherty uses about 4 person-years for implementation. The implementation figure differs between these secondary statements, and the SOSP 2009 paper was not re-read here (UNVERIFIED which figure is right).
- Synthesis: token costs are reported in incompatible units (output tokens, subscription dollars, USD per task, agent-hours, KB of machine code per hour). No two 2026 case studies can be compared directly on cost.

### F.4 "LLMs make verification feasible at scale": the claim and its qualifications

- The claim:
  - Anthropic, 2026-10-22: the post's title is "LLMs are making formal software verification feasible at a much larger scale". It says "we show this is no longer the case: LLMs can now produce formal proofs at large scale" (https://www.anthropic.com/research/formal-verification).
  - DeepMind, 2026-11-10: "The results suggest that AI can make formal verification, historically too expensive for most software, practical for real-world systems."
  - de Moura, 2026-02-28: "When AI can generate verified software as easily as unverified software, verification is no longer a cost."
  - Kleppmann, 2025-12-08: "If formal verification becomes vastly cheaper, then we can afford to verify much more software."
  - Math Inc: "scalable autoverification of all future software" (D.7).
  - &Truth: "100x or more" plus "another 100x" (D.5).
  - Galois (Santiago Cuéllar), 2026-06-15, https://www.galois.com/articles/formal-verification-has-become-essential : "AI makes proof abundant; formal methods must make trust abundant."
- Qualifications from the same sources:
  - Anthropic: "“Formally verified” does not mean “bug-free.”" Its results cover "single-threaded, static RISC-V binaries linked against musl libc" (D.2).
  - Anthropic appendix: agent proofs are "verbose". "Experience from other agent-based verification projects, such as MachCSL, suggests that the answer might be no: the agents hit a complexity wall with the verbose proof style" (D.2).
  - Kaashoek & Zeldovich: agents fell into multi-day "infinite spiral[s]" on some design changes, and the fix was "stopping the agent, discarding its work, and starting over with a more precise goal statement" (D.1).
  - Galois: "Verified systems are still rare, expensive, and mostly isolated from one another." It calls the fragmentation "Formal Babel".
  - BAIF: "formal-washing" (F.2).
- Benchmark side (Sections B and C): function-level and competition suites are saturated or near it. Lean PutnamBench reached 672/672 by several systems in Aug–Nov 2026; DafnyBench reached 96% for the model union; CLEVER reached up to 96.2% on entries with sound reference specs. Systems-scale suites are high but not closed: VeruSAGE-Bench 94%, Vero 27/43 repositories. Intent-aligned end-to-end solutions remain rare (VerifyThisBench, F.1).
- Synthesis: the 2026 case studies agree that machine-checked proof of real code is now affordable for single projects of 10^3–10^5 instructions or lines (xv6 8,725 instructions; libsignal about 140,000 AArch64 instructions; OSS-Fuzz median 18,000 RISC-V instructions). They also agree that what was proved depends on human-reviewed top-level specifications and on trusted semantics, which remain the expensive and contested part.

## Timeline

The 24 items most relevant to the review. Details and caveats are in the sections given in brackets.

| Date | Event | Source |
|---|---|---|
| 1969-10 | Hoare, "An axiomatic basis for computer programming", CACM 12(10):576–580 [A.2] | https://doi.org/10.1145/363235.363259 |
| 2001-09 / 2002-07 | Separation logic: O'Hearn, Reynolds and Yang (CSL 2001); Reynolds (LICS 2002) [A.4] | https://doi.org/10.1007/3-540-44802-0_1 ; https://doi.org/10.1109/LICS.2002.1029817 |
| 2009-07 | Leroy, "Formal verification of a realistic compiler" (CompCert), CACM 52(7) [A.5] | https://doi.org/10.1145/1538788.1538814 |
| 2009-10-11 | Klein et al., "seL4: formal verification of an OS kernel", SOSP '09 [A.6] | https://doi.org/10.1145/1629575.1629596 |
| 2023-06-27 | LeanDojo / ReProver: open tooling for LLM provers in Lean [B.1] | https://arxiv.org/abs/2306.15626 |
| 2024-07-25 | AlphaProof and AlphaGeometry 2 reach IMO 2024 silver-medal standard (28/42) [B.3] | https://deepmind.google/discover/blog/ai-solves-imo-problems-at-silver-medal-level/ |
| 2025-07-23 / 07-28 | IMO 2025 in Lean: Seed-Prover IMO-certified 30 points; Aristotle 5 of 6 problems [B.7] | https://seed.bytedance.com/en/blog/bytedance-seed-prover-achieves-silver-medal-score-in-imo-2025 ; https://arxiv.org/abs/2510.01346 |
| 2025-09-26 | "Vericoding" defined: 12,504 specs; 82% Dafny, 44% Verus, 27% Lean [C.8.1] | https://arxiv.org/abs/2509.22908 |
| 2025-10-16 | Anthropic introduces Agent Skills (SKILL.md); open standard 2025-12-18 [E.1] | https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills |
| 2025-12-08 | Kleppmann, "Prediction: AI will make formal verification go mainstream" [F.4] | https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html |
| 2025-12-20 | VeruSAGE-Bench: 849 system-level Verus tasks; v3 (2026-11-14) reports Opus 4.5 at 94% [C.2.6] | https://arxiv.org/abs/2512.18436 |
| 2026-03-05 | Sir Tony Hoare dies, aged 92 [A.9] | https://www.wolfson.ox.ac.uk/news/wolfson-emeritus-fellow-professor-sir-tony-hoare-dies/ |
| 2026-04-20 | Signal Shot launched (Beneficial AI Foundation, Signal, Lean FRO) [D.11] | https://www.beneficialaifoundation.org/signal-shot |
| 2026-07-13 | Microsoft: SymCrypt Rust ML-KEM and SHA3 proved in Lean via Aeneas, with agent-written proofs [D.10] | https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/ |
| 2026-07-26 | Amazon makes "the single largest donation in the FRO's history" to the Lean FRO [D.9] | https://www.amazon.science/news/amazon-is-investing-in-the-lean-focused-research-organization |
| 2026-08-26 | First full PutnamBench Lean solve recorded (672/672, Aleph); several more by November [B.17] | https://github.com/trishullab/PutnamBench/blob/main/docs/results.json |
| 2026-09-03 | MIT MachCSL: xv6 proved on the Sail RISC-V model; about 1.6M lines of Rocq written mainly by Claude Code agents in 102 days [D.1] | https://arxiv.org/abs/2609.04043 |
| 2026-10-22 | Anthropic and Theorem: 239 OSS-Fuzz entry points in 123 libraries proved crash-free as RISC-V binaries; about 180M lines of Rocq [D.2] | https://www.anthropic.com/research/formal-verification |
| 2026-10-27 | Harmonic's Aristotle extended to C and Verilog (Rust on 2026-11-16) [D.4] | https://www.harmonic.fun/news/aristotle-software-hardware-verification/ |
| 2026-10-29 | &Truth launches with a $70M seed for Lean-based software verification [D.5] | https://andtruth.com/press/andtruth-emerges-from-stealth/ |
| 2026-11-02 | GenProof QuickProof, "Proofs are cheap now. Specs are next" [D.6, F.1] | https://www.genproof.com/blog/quickproof |
| 2026-11-10 | Google DeepMind's AlphaProof Code: libsignal proved at the AArch64 level; about 6.5M lines of agent-written Lean [D.3] | https://deepmind.google/blog/introducing-alphaproof-code/ |
| 2026-11-30 | AWS Project C2: LLM agents with Lean find over 800 bugs in 22 open-source projects [D.9] | https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss |
| 2026-12-14 | Meta, "Code Proof For Everybody" (LHL; Cert, Flight and Breeze; `code-proof` skill) | https://research.meta.ai/blog/code-proof-for-everybody |

