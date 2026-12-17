# Response to reviewers

**Manuscript:** iPermit: A Face Verification Virtual Driving-License Platform for Digital Traffic Enforcement
**Conference:** EMERGIN 2027 (decision: Provisional Acceptance with Major Revisions)

> **For the authors, before submitting.** (1) Reviewers are numbered 1, 2, 3 in the order the comments were
> received; check this matches the numbering in CMT and fix the headings if not. (2) The `[AUTHORS: …]`
> notes mark statements only you can confirm. Delete each note once it is settled. (3) Section, table and
> figure numbers are the **final** numbers after all edits (see `REVISION_CHANGES.md`). All changes are
> highlighted in the revised manuscript.

We thank the reviewers for their careful reading and constructive comments. We have revised the manuscript
accordingly. All changes are highlighted in the revised version. The main changes are:

- Both face datasets were **re-evaluated without CLAHE**, the deployed configuration. False reject rates at the 0.42 threshold are now 1.384% (LFW) and 7.105% (Bollywood). All tables, text and the Conclusion use these numbers (Section V-A, Tables 3–4, Section VII).
- We added a **1:N identification evaluation** (Section V-C, Table 6) and **DET curves** that justify the 0.42 threshold (Fig. 5).
- We added a **comparison with our earlier work and with ISO/IEC 18013-5** (Section V-E, Table 7).
- We added a **Limitations and Ethical Considerations** section with a threat model (Section VI, Table 8) and moved the unbuilt violation detection to Future Work (Section VIII).
- We gave the **exact risk-level rules and badge tiers** (Section IV-D, Table 2) and confirmed the demerit model is a rolling 12-month window.
- We fixed the table numbering, the 1,367 vs 1,385 image count, the citation order, and converted the references to IEEE format.

Two requests could not be fully met in this revision. A usability or field study with officers was not carried out, and
signed QR tokens, liveness detection and a key management service are not implemented. We state both openly in
Section VI-A and plan them in Section VIII. Details are given below.

---

## Reviewer 1

| # | Reviewer comment | Our response | Where in the revised paper |
|---|---|---|---|
| 1.1 | The paper reports EER thresholds (0.194, 0.209) in Table 3 but uses a 0.42 operating threshold, which is not explained. | We now explain the choice. A DET curve for both datasets (Fig. 5) shows the trade-off: at the EER threshold about 0.3% (LFW) and 1.1% (Bollywood) of impostor pairs would be accepted, whereas at 0.42 the false accept rate falls to about 0.002% and 0.003%, at the cost of a higher false reject rate. We also state that a rejected match is resolved by the officer verifying the driver manually. The EER thresholds were re-computed in the no-CLAHE run (0.186 and 0.206). | V-A (paragraph after Table 4), Fig. 5 |
| 1.2 | There is no standalone Limitations section. | We added Section VI, "Limitations and Ethical Considerations", with a Limitations subsection (public celebrity data instead of Sri Lankan drivers, no liveness detection, 1:N tested only with small galleries, unbuilt violation detection, untested push notifications and offline queue on a device, simulated payments, unvalidated thresholds, no usability study). | VI-A |
| 1.3 | The reviewer's summary describes the demerit scheme as a "10-point annual" pool, while the paper also says 12 months. | The scheme is a **rolling 12-month window**, not an annual reset: each violation's points count for 12 months from confirmation, and a driver is suspended when the counted points reach 10. We made the wording consistent everywhere and added Fig. 3 (points lifecycle) to show it. | IV-C, Fig. 3 |

## Reviewer 2

| # | Reviewer comment | Our response | Where in the revised paper |
|---|---|---|---|
| 2.1 | Table 2–4 captions and contents are mismatched. | We renumbered the tables in order of first mention (Table 3 datasets, Table 4 verification, Table 5 CLAHE ablation, and the new Tables 2, 6, 7 and 8), and checked that every caption and in-text reference matches its table. We also removed a stray table reference from the first sentence of Section V-A. | Tables 2–8, V-A, V-B |
| 2.2 | The LFW image count is 1,367 in one place and 1,385 in another. | The correct count for the evaluation is **1,385**, and the pair counts now agree (1,385 × 1,384 ÷ 2 = 9,395 + 949,025). The 1,367 figure came only from the earlier paired CLAHE test, which dropped 18 images in which two faces were detected. The text now explains this. | V-A (Table 3), V-B |
| 2.3 | EER values (0.194 / 0.209) are shown against a 0.42 threshold without explanation. | See response 1.1. | V-A, Fig. 5 |
| 2.4 | Violation detection is described but not built. | We removed it from the architecture figure (Fig. 2) and from Section III-B. It now appears only as a limitation and as future work. | III-B, Fig. 2, VI-A, VIII |
| 2.5 | `localStorage` vs SQLite caveat, and the offline queue is not encrypted. | The mobile app stores the queue in **SQLite on the phone**; the browser build used for testing keeps it in `localStorage`. We now state this, and that the queue is not encrypted and was not tested on a physical device. The threat model lists the risk of a lost or stolen officer phone and the planned fix (an encrypted queue). | IV-F, VI-A, VI-B (Table 8) |
| 2.6 | Typos ("horizoncampus", Fig. 3 caption). | Corrected, and the Fig. 3 caption was rewritten. | Throughout, Fig. 3 |
| 2.7 | No standalone Limitations section. | See response 1.2. | VI-A |

## Reviewer 3

| # | Reviewer comment | Our response | Where in the revised paper |
|---|---|---|---|
| 3.1 | Re-run all biometric evaluations on the deployed configuration (no CLAHE) for both datasets; make Table 3 and the Conclusion reflect what is deployed. | Done. We re-ran the full pipeline on both datasets without CLAHE (same seed, up to 15 images per person, same bootstrap). At the 0.42 threshold: LFW FAR 0.002%, FRR 1.384%, EER 0.310%; Bollywood FAR 0.003%, FRR 7.105%, EER 1.099%. The verification tables, the text and the Conclusion now use these numbers, and the sentence saying CLAHE was used in the evaluation was removed. | V-A (Tables 3, 4), V-B (Table 5), VII |
| 3.2 | Add a 1:N identification evaluation (rank-k accuracy, FPIR against gallery size) and justify the 0.42 threshold with DET/ROC curves. | We added an open-set 1:N test that mirrors the backend: templates are the mean of four photos, search is by inner product, and a match is accepted at 0.42 or higher. Galleries of 10, 25 and 50 people were drawn 200 times each. With 50 people the correct driver was the top candidate in 99.85% (LFW) and 99.57% (Bollywood) of searches, and a stranger was matched in 0.05% and 0.08%. FPIR rises with gallery size, and we state that the results do not transfer to a national database. DET curves for verification are in Fig. 5. | V-C, Table 6, V-A, Fig. 5 |
| 3.3 | Fix the swapped table captions, the reversed reading of the CLAHE result, and the 1,367 vs 1,385 discrepancy. | Table numbering and the 1,367 vs 1,385 count: see responses 2.1 and 2.2. For the CLAHE result, we corrected the reading: CLAHE **increased** the false reject rate (LFW 2.905% with CLAHE, 1.384% without; Bollywood 9.886% and 7.105%), so it was removed from the deployed system. The test now covers both datasets and reports the mean genuine score. | V-A, V-B, Table 5 |
| 3.4 | Say clearly what is new compared with [22] and with ISO 18013-5 mDL deployments, and add a comparison table. | The Introduction now states what the platform adds to our earlier work [3] (a working mobile application, web dashboard and enforcement workflow). Section V-E compares iPermit with ISO/IEC 18013-5 (Table 7) and with the earlier work (text). The comparison shows where the standard is stronger (offline verification, issuer-signed data) and what the standard does not cover (applications, violations, points, fines, appeals, offline recording). The earlier paper is now reference [3] because the citation order was corrected. | I, V-E, Table 7 |
| 3.5 | Remove or move unbuilt features (YOLOv8 violation detection) to Future Work. | Automatic violation detection was removed from the architecture section and from the architecture figure. It is stated as not built in the Limitations and as planned work in Future Work. | III-B, Fig. 2, VI-A, VIII |
| 3.6 | Settle the demerit model (annual reset vs rolling window) and define the risk-analyzer precedence and badge-tier logic exactly. | The model is a **rolling 12-month window**. We gave the exact rules as a decision table (Table 2: high, medium and low conditions, checked in that order) and the exact badge formula and tier boundaries (Platinum 90 or more, Gold 75–89, Silver 60–74, Bronze 40–59, At Risk below 40; a suspended license is always shown as Suspended). We also corrected a mistake in the earlier text: drunk driving and two violations in 90 days give a **high**, not a medium, risk level. | IV-C, IV-D, Table 2 |
| 3.7 | Add at least a small usability or field study with officers, or a simulated roadside trial, plus latency figures. | **Latency figures are added; the usability study is not.** We measured the roadside face search and the offline synchronization on the backend (laptop, CPU only, no network time). The face search took a median of 408–504 ms for galleries of 10 to 100 drivers, of which about 380–430 ms is face detection and embedding; an exact FAISS lookup takes 17 ms at 100,000 templates and 121 ms at 1,000,000. Storing a new offline violation took a median of 44 ms, and draining a queue of 50 took 2.06 s. **We did not carry out a usability study or a trial with officers.** We state this in the Limitations and plan a usability study or simulated roadside trial in Future Work. `[AUTHORS: edit this answer if you add any usability data before submitting.]` | V-D (response time), VI-A, VIII |
| 3.8 | Add an ethics and data-protection subsection: consent, dataset licensing, retention, a fairness plan, and a threat model (QR replay, unencrypted queue, key storage). | Done. Section VI-C covers biometric data under the Personal Data Protection Act, what the prototype already does (encrypted and separated templates, an audit log with no biometric data, the officer's decision always required, erasure when a driver is deleted), what is still missing (informed consent, a retention period, self-service deletion), dataset use and licensing, and a fairness plan (a consented Sri Lankan sample with error rates by sex, age group and ethnic group). Table 8 is the threat model, including QR replay, photo spoofing, the unencrypted offline queue, the master key and audit-log tampering. | VI-B (Table 8), VI-C |
| 3.9 | Strengthen security: signed, offline-verifiable QR or mDL tokens, liveness detection, and a KMS/HSM for the master key. | **These are not implemented in this revision.** We document each as a current limitation with its planned improvement (Table 8) and list them in Future Work, with signed offline-verifiable tokens following ISO/IEC 18013-5. | VI-B (Table 8), VIII |
| 3.10 | Thorough language editing, and convert the references to IEEE format. | The reference list is now in IEEE format (22 entries) and cited in order of first appearance. We corrected the language problems in the abstract and in the Related Work and Implementation sections. `[AUTHORS: add "and the whole manuscript was proofread" only if a full proofreading pass was done.]` | References, Abstract, II, IV |

---

## Items for the authors to settle before sending

- [ ] Confirm the reviewer numbering (1, 2, 3) against CMT.
- [ ] Decide the final answer to **3.7**. Latency is now measured (see `docs/evaluation/results_no_clahe/latency_results.md`); the usability study is still not done.
- [ ] Confirm the language-editing statement in **3.10**.
- [ ] Confirm that **2.5** matches the sentence added to Section IV-F (see `REVISION_CHANGES.md`, step 16).
- [ ] Fill the reference placeholders (`[YEAR]`, `[DATE]`) and check every URL.
- [ ] Read the full email from CMT for the deadline and the upload steps.
