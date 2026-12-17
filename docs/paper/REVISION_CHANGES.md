# iPermit paper: revision change log (EMERGIN 2027)

**Purpose.** This file lists every change to make in the Word file so that it answers the reviewers of
"iPermit: A Face Verification Virtual Driving-License Platform for Digital Traffic Enforcement"
(decision: *Provisional Acceptance with Major Revisions*, EMERGIN 2027, 5–6 Feb 2027).
A team member can follow it from top to bottom and edit the document without any other context.
Text in quote blocks (`>`) is ready to copy and paste.

**File to edit:** `conference-paper final version.docx` (IEEE two-column template).
**Rule from the email:** all changes must be **clearly highlighted** in the revised manuscript.
The deadline and upload steps were cut off in the email screenshot. Read the full email before submitting.

---

## 0. Before you start

1. Make a copy of the file and work on the copy.
2. Turn on **Track Changes** (Word: Review → Track Changes). In Word for the web: Review → Track Changes → For Everyone.
   If Track Changes is not possible, highlight every new or changed text in **yellow** instead.
3. Do the steps **in the order below**. Steps 1 and 2 renumber things, and the pasted text in the later steps already uses the **final** numbers.
4. Tick the box at the end of each step when done.

---

## 1. Final structure (what the paper looks like when finished)

### Sections

| No. | Title | Status |
|---|---|---|
| I | Introduction | one sentence replaced (step 5) |
| II | Related Work | small wording fixes (step 16) |
| III | System Overview (A Requirements, B Architecture, C Technology Stack) | one sentence removed, Fig. 2 replaced (step 6) |
| IV | Implementation (A–G) | IV-D rewritten + new Table 2 (step 7) |
| V | Discussion and Evaluation | |
| V-A | Face Verification on Public Data | numbers replaced (step 9) |
| V-B | CLAHE Ablation | rewritten (step 10) |
| **V-C** | **1:N Identification** | **new** (step 11) |
| V-D | Software Testing | was V-C, only the letter changes |
| **V-E** | **Comparison with Related Systems** | **new** (step 12) |
| **VI** | **Limitations and Ethical Considerations** | **new** (step 13) |
| VII | Conclusion | two sentences replaced (step 14) |
| **VIII** | **Future Work** | **rewritten** (step 14) |
| | References | replaced with the IEEE list (step 15) |

### Tables

| Final no. | Caption | Where | Old no. in the file |
|---|---|---|---|
| 1 | Technology stack | III-C | 1 (unchanged) |
| **2** | **Risk level rules (checked in order)** | IV-D | **new** |
| 3 | Evaluation datasets and pairs | V-A | was 2 |
| 4 | Verification error at operating threshold of 0.42 | V-A | was 3 |
| 5 | CLAHE ablation on both datasets | V-B | was 4 |
| **6** | **Open-set 1:N identification at threshold 0.42** | V-C | **new** |
| **7** | **Comparison with ISO/IEC 18013-5** | V-E | **new** |
| **8** | **Threat model of the current prototype** | VI-B | **new** |

### Figures

| Final no. | Caption | Source file | Status |
|---|---|---|---|
| 1 | Mobile app screens | already in the paper | unchanged |
| 2 | System architecture of iPermit | `docs/paper/figures/fig1_architecture.drawio` | **replace** (step 6) |
| 3 | Points lifecycle | `docs/paper/figures/fig2_points_lifecycle.drawio` | **replace** (step 8) |
| 4 | Offline violation recording and idempotent synchronization | `docs/paper/figures/fig3_offline_sync.drawio` | **replace** (step 8) |
| **5** | **DET curves for verification** | `docs/evaluation/results_no_clahe/fig_det_curve.png` | **new** (step 9) |
| 6 (optional) | DET curves for 1:N identification | `docs/evaluation/results_no_clahe/fig_identification_det.png` | **new, only if space allows** (step 11) |

---

## 2. Step 1. Renumber the citations (do this first)

The earlier paper (old [22]) is cited in the introduction before [3], so it becomes **[3]** and the old [3] to [21] each move up by one. [1] and [2] stay.

| Old | New | Source |
|---|---|---|
| [22] | **[3]** | our earlier paper (Vindyani et al., HIRS 2025) |
| [3] | [4] | Alymbaeva (Lao PDR) |
| [4] | [5] | ISO/IEC 18013-5 |
| [5] | [6] | Zhao, face recognition survey |
| [6] | [7] | ArcFace |
| [7] | [8] | RetinaFace |
| [8] | [9] | FAISS |
| [9] | [10] | Liu and Albina |
| [10] | [11] | LFW |
| [11] | [12] | ISO/IEC 30107-3 |
| [12] | [13] | Wang and Li |
| [13] | [14] | Rudin |
| [14] | [15] | Kleppmann (local-first) |
| [15] | [16] | RFC 9110 |
| [16] | [17] | Personal Data Protection Act (PDPA) |
| [17] | [18] | Zuiderveld (CLAHE) |
| [18] | [19] | NIST SP 800-38D |
| [19] | [20] | NIST SP 800-57 |
| [20] | [21] | RFC 8032 |
| [21] | [22] | Kaggle dataset |

Use **Find and Replace** (Ctrl+H, Replace All). Run the pairs **in exactly this order**:

`[22]`→`[99]`, `[21]`→`[22]`, `[20]`→`[21]`, `[19]`→`[20]`, `[18]`→`[19]`, `[17]`→`[18]`, `[16]`→`[17]`, `[15]`→`[16]`, `[14]`→`[15]`, `[13]`→`[14]`, `[12]`→`[13]`, `[11]`→`[12]`, `[10]`→`[11]`, `[9]`→`[10]`, `[8]`→`[9]`, `[7]`→`[8]`, `[6]`→`[7]`, `[5]`→`[6]`, `[4]`→`[5]`, `[3]`→`[4]`, and last `[99]`→`[3]`.

(The first pair parks the old [22] as [99] so it is not mixed up with the old [21].)
The reference list itself is replaced in step 15. Do **not** paste any new text that cites sources before this step is finished.

- [ ] Step 1 done. Check that the first citations appear in order: [1], [2], [3] in the introduction.

## 3. Step 2. Renumber the table captions and mentions

Change **from the end**, so a number is never changed twice: **Table 4 → Table 5**, then **Table 3 → Table 4**, then **Table 2 → Table 3**. Change both the captions and every mention in the text ("Table 2", "Table 3", "Table 4").

Result: the datasets table is Table 3, the verification table is Table 4, the CLAHE table is Table 5. Table 2 is left free for the new risk table.

- [ ] Step 2 done.

---

## 4. Step 3. Abstract fixes

Two problems in the abstract:
1. "in this paper, we present iPermit" starts with a small letter. Change to **"In this paper, we present iPermit"**.
2. The sentence "In addition, an offline violation mechanism first sync queue allows officers to document violations when they are not connected to the network and sync the violations later without duplication." is garbled. Replace it with:

> In addition, an offline-first queue allows officers to record violations when they are not connected to the network and to synchronize them later without duplication.

Also change "Face Verification is done with" to "Face verification is done with".

- [ ] Step 3 done.

---

## 5. Step 4. Check the renumbering

Before adding any new text, read through the paper once and confirm:
- Every citation number now appears in increasing order at its first use ([1], [2], [3] in the introduction, then [4] and [5] in II-A, and so on up to [22] in V-A).
- The captions and mentions of Tables 3, 4 and 5 match (datasets, verification, CLAHE). Table 2 does not exist yet.

- [ ] Step 4 done.

---

## 6. Step 5. Introduction: say what is new compared with the earlier paper

**Reviewer 3:** state the novelty compared with the earlier work and with ISO/IEC 18013-5.

**Where:** Introduction. Find the sentence beginning "This study extends our previous work which mainly discuss the proposed system into a working mobile application…" (it ends with the citation, which is now [3]).

**Replace the whole sentence with:**

> This study extends our earlier work [3], which presented the proposed system and a facial recognition prototype, into a working platform that includes a mobile application for drivers and police officers, a web dashboard for administrators, and the enforcement workflow described in Section III. Section V-E compares the platform with the earlier work and with ISO/IEC 18013-5 [5].

- [ ] Step 5 done.

---

## 7. Step 6. Architecture: remove the unbuilt violation detection

**Reviewers 1, 2 and 3:** unbuilt features (automatic violation detection) must not appear in the main text or figure. It now appears only in Limitations and Future Work.

1. **Section III-B (Architecture).** Delete this sentence: **"Violation detection is indicated as planned but not built, and is automated."**
2. **Fig. 2.** Replace the picture with the new one. Open `docs/paper/figures/fig1_architecture.drawio` at https://app.diagrams.net and export it:
   - File → Export as → **SVG** (or **PNG at 3×** if the SVG text looks wrong in Word)
   - Look: **Light**, Border width: **10**, "Include a copy of my diagram": **off**, Transparent background: **off**
   - The new figure has **no** "Violation detection (planned)" box and **no** "Planned" legend entry.
3. Keep the caption "Fig. 2. System architecture of iPermit".

- [ ] Step 6 done.

---

## 8. Step 7. IV-D Behavior analysis: exact risk rules and badge tiers

**Reviewer 3:** define the risk analyzer precedence and the badge tiers exactly. **Also fixes a factual error:** the old text said drunk driving and two violations in 90 days give "at least medium"; in the code they give **high**.

**Where:** under the heading "D. Behavior analysis and badges". Replace the whole paragraph with:

> The system assigns each driver a low, medium or high risk level using fixed rules applied to the violations of the last 24 months. The rules are checked in order, as shown in Table 2: if any high-risk condition is true, the driver is high risk; otherwise, if any medium-risk condition is true, the driver is medium risk; otherwise the driver is low risk. The system also estimates the days left until suspension from the points added in the last 90 days, and gives safety tips based on the most common violation type. Each driver also receives a badge based on a safety score. The score is 100, minus 5 for each active demerit point, minus 0.5 for each demerit point ever recorded, minus 5 for each unpaid fine, plus 1 for every 90 days the license has been held (up to 10), and is limited to 0–100. The badge is Platinum for a score of 90 or more, Gold for 75–89, Silver for 60–74, Bronze for 40–59 and At Risk below 40. A suspended license is always shown as Suspended, whatever the score. The risk analyzer has 20 unit tests and the badge rules have 18.

**Insert directly after it** (caption style: same as the other tables, centered above the table):

**TABLE 2. RISK LEVEL RULES (CHECKED IN ORDER)**

| Risk level | The driver gets this level if any of these is true |
|---|---|
| High | License is suspended; a drunk-driving violation in the last 24 months; 2 or more violations in the last 90 days; 7 or more active points |
| Medium | 1 violation in the last 90 days; 2 or more violations in the last 24 months; license suspended before; violations increasing compared with before; 4 to 6 active points |
| Low | None of the above |

*Source of the rules:* `backend/app/core/behaviour.py`; badge formula: `backend/app/services/badge_service.py`.

- [ ] Step 7 done.

---

## 9. Step 8. Replace Fig. 3 and Fig. 4

Replace the old pictures with the new vector figures, exported with the same settings as in step 6.

| Figure | Source file | Caption to keep or use |
|---|---|---|
| Fig. 3 | `docs/paper/figures/fig2_points_lifecycle.drawio` | Fig. 3. Points lifecycle. Paying a fine does not change points; an overturned appeal reverses the fine and the violation stops counting. |
| Fig. 4 | `docs/paper/figures/fig3_offline_sync.drawio` | Fig. 4. Offline violation recording and idempotent synchronization. |

Make each figure fit one column (about 8.5 cm) or span both columns, as the template requires. If the text in a figure looks too small at that width, tell the person who owns the `.drawio` files, because the figures can be redrawn with larger text.

- [ ] Step 8 done.

---

## 10. Step 9. V-A Face Verification: replace with the re-run numbers (no CLAHE)

**Reviewers 1, 2, 3:** the results must come from the deployed setting (CLAHE off), the table captions and numbers must agree, and the 0.42 threshold must be justified.

**What changed:** both datasets were re-run **without CLAHE**. Results are in `docs/evaluation/results_no_clahe/` (see section 19 for the file list). The old numbers (with CLAHE) must not remain anywhere in the paper.

### 9a. Replace the first paragraph of V-A

The old paragraph had a stray "Table 2" in the middle of a sentence and said CLAHE was used. Replace it with:

> We evaluated verification using the False Accept Rate (FAR), False Reject Rate (FRR) and Equal Error Rate (EER) on two public datasets, LFW [11] and the Bollywood celebrity faces set from Kaggle [22], whose faces are closer to the South Asian user base (Table 3). Both evaluations used the buffalo_l pipeline (RetinaFace and ArcFace), a 640×640 detector input and seed 42 so that the comparison is like-for-like. Both used the deployed configuration, without CLAHE. Up to 15 usable images were taken per person, and images with no detected face or with more than one detected face were skipped. The 1,000 replicates identity level bootstrap was used to generate the confidence intervals.

### 9b. Table 3 (datasets): change the LFW row only

**TABLE 3. EVALUATION DATASETS AND PAIRS**

| Dataset | People | Usable images | Genuine pairs | Impostor pairs |
|---|---|---|---|---|
| LFW | 96 | **1,385** | **9,395** | **949,025** |
| Bollywood | 100 | 1,500 | 10,500 | 1,113,750 |

(Check: 1,385 × 1,384 ÷ 2 = 958,420 = 9,395 + 949,025.)

### 9c. Table 4 (verification): replace all the numbers

**TABLE 4. VERIFICATION ERROR AT OPERATING THRESHOLD OF 0.42**

| Dataset | FAR [95% CI] | FRR [95% CI] | EER (threshold) | TAR at FAR = 0.1% |
|---|---|---|---|---|
| LFW | 0.002% [0.000–0.009] | 1.384% [0.654–2.267] | 0.310% (0.186) | 99.670% |
| Bollywood | 0.003% [0.000–0.010] | 7.105% [5.695–8.705] | 1.099% (0.206) | 98.524% |

### 9d. Replace the paragraph after Table 4

> Table 4 shows the results at the 0.42 threshold. There were 15 false accepts out of 949,025 impostor comparisons on LFW and 28 out of 1,113,750 on the Bollywood dataset. The corresponding FRRs were 1.4% (130/9,395) for LFW and 7.1% (746/10,500) for Bollywood. The EER occurs at thresholds of 0.186 for LFW and 0.206 for Bollywood. Fig. 5 shows the trade-off. At the EER threshold, about 0.3% of impostor pairs on LFW and 1.1% on Bollywood would be accepted, whereas at 0.42 the FAR falls to about 0.002% and 0.003%, at the cost of a higher FRR. Because accepting the wrong person is the more serious error, and a rejected match is resolved by the officer verifying the driver manually, the system uses the stricter threshold. The higher FRR on Bollywood indicates a possible reliability limitation, and these results do not support any claims about demographic fairness.

(The old sentence "CLAHE was used in the evaluations in Table 3, but it is not used in the deployed system." is deleted. It is no longer true.)

### 9e. Add Fig. 5 (new figure)

Insert `docs/evaluation/results_no_clahe/fig_det_curve.png` below that paragraph, at column width.
Caption: **Fig. 5. DET curves for LFW and Bollywood; circles mark the 0.42 operating threshold.**

- [ ] Step 9 done.

---

## 11. Step 10. V-B CLAHE ablation: now both datasets

**Reviewer 3:** the CLAHE test must cover both datasets, and 1,367 vs 1,385 images must be explained. Replace the whole text of V-B and replace Table 5 with this.

> To test the pre-processing step, we ran the full evaluation twice on both datasets, once with CLAHE and once without it (Table 5). Without CLAHE, the false reject rate at the 0.42 threshold fell from 2.905% to 1.384% on LFW and from 9.886% to 7.105% on Bollywood, and the mean genuine score rose on both datasets. The false accept rate and EER stayed almost the same. The face detector accepts slightly different images with and without CLAHE (for example, 276 versus 285 LFW photos were rejected for containing more than one face), so the two runs do not use exactly the same photos. A paired test on 1,367 identical LFW images gave the same result (FRR 2.95% with CLAHE and 1.37% without). CLAHE therefore reduced the accuracy of the ArcFace model, and it was removed from the deployed system. This test does not show how CLAHE behaves under extreme lighting.

**TABLE 5. CLAHE ABLATION ON BOTH DATASETS**

| Dataset | Condition | FRR | FAR | EER (threshold) | Mean genuine score |
|---|---|---|---|---|---|
| LFW | With CLAHE | 2.905% | 0.001% | 0.318% (0.194) | 0.6322 |
| LFW | Without CLAHE | 1.384% | 0.002% | 0.310% (0.186) | 0.6678 |
| Bollywood | With CLAHE | 9.886% | 0.003% | 1.125% (0.209) | 0.5607 |
| Bollywood | Without CLAHE | 7.105% | 0.003% | 1.099% (0.206) | 0.5885 |

- [ ] Step 10 done.

---

## 12. Step 11. New subsection V-C: 1:N identification

**Reviewer 3:** add a 1:N identification evaluation. The police search in the app is a 1:N search (face against all enrolled templates), so this is the realistic test.
**Where:** a new subsection after V-B, titled **C. 1:N Identification**. (Software Testing becomes **D**.)

> Officers also search a driver's face against all enrolled templates, so we tested open-set 1:N identification on the same embeddings. The test mirrors the backend: each person is enrolled as the re-normalized mean of four random photos, and the remaining photos (about 11 per person) are searched against the gallery by inner product, with a match accepted only at a similarity of 0.42 or higher. Galleries of 10, 25 and 50 people were drawn at random 200 times each, and photos of people outside the gallery served as strangers. Table 6 reports the rate at which the correct person was the top candidate (rank-1) or among the three candidates shown to the officer (rank-3), the false negative identification rate (FNIR, a genuine driver not identified), the false positive identification rate (FPIR, a stranger matched) and the rate at which a wrong enrolled driver was accepted.
>
> With a gallery of 50 people, the correct driver was the top candidate for 99.85% of LFW and 99.57% of Bollywood searches. A stranger was matched in 0.05% and 0.08% of searches, and a wrong enrolled driver was accepted in 0.04% and 0.07%. The FNIR is lower than the 1:1 FRR in Table 4 because the template averages four photos, which is less noisy than a single photo. The FPIR rises with gallery size (on Bollywood from 0.02% with 10 people to 0.08% with 50), so these results do not transfer to a national database of millions of drivers, where the officer's confirmation of the candidate and the QR and NIC fallbacks remain essential.

**TABLE 6. OPEN-SET 1:N IDENTIFICATION AT THRESHOLD 0.42 (MEAN OF 200 RANDOM SPLITS, %)**

| Dataset | Gallery | Rank-1 | Rank-3 | FNIR | FPIR | Wrong driver |
|---|---|---|---|---|---|---|
| LFW | 10 | 99.89 | 99.96 | 0.30 | 0.01 | 0.00 |
| LFW | 25 | 99.88 | 99.94 | 0.27 | 0.03 | 0.01 |
| LFW | 50 | 99.85 | 99.88 | 0.27 | 0.05 | 0.04 |
| Bollywood | 10 | 99.67 | 99.80 | 0.85 | 0.02 | 0.00 |
| Bollywood | 25 | 99.59 | 99.68 | 0.95 | 0.04 | 0.03 |
| Bollywood | 50 | 99.57 | 99.63 | 0.88 | 0.08 | 0.07 |

**Optional Fig. 6** (only if the page limit allows): `docs/evaluation/results_no_clahe/fig_identification_det.png`.
If used, add one sentence: "Fig. 6 shows that 0.42 lies at the knee of the identification DET curve."
Caption: **Fig. 6. Open-set 1:N DET curves (gallery of 50); circles mark the 0.42 threshold.**

*Source:* `docs/evaluation/identification_1n.py`, output in `results_no_clahe/identification_1n.md`. The 95% ranges over the 200 splits are in that file.

- [ ] Step 11 done.

---

## 12b. Step 11b. Add a "Response time" paragraph to V-D (Software Testing)

**Reviewer 3:** latency figures. Add this paragraph at the end of **V-D Software Testing** (no new table, so the table numbers stay as they are). Source: `docs/evaluation/results_no_clahe/latency_results.md`.

> We also measured the response time of the roadside face search and of offline synchronization. The backend ran on a laptop with 8 CPU threads and no GPU, with PostgreSQL, and requests were sent by an in-process client, so network time is not included. For the face search, 100 requests were timed with galleries of 10, 50 and 100 enrolled drivers, using public LFW photos. The median end-to-end time was between 408 and 504 ms, of which 377 to 426 ms was face detection and embedding; the FAISS lookup took 2 ms or less. A 4032×3024 photo gave a median of 522 ms, and the 95th percentile was about 0.9 to 1.1 s. An exact FAISS search over random vectors took 17 ms for 100,000 templates and 121 ms for 1,000,000, so inference dominates until the gallery is very large. For offline synchronization, storing a new violation (violation, fine, points and badge update in one transaction) took a median of 44 ms on the server, and a replayed violation that was already stored took 11 ms. Sending a queue of 10, 25 and 50 violations one by one took 0.46, 1.07 and 2.06 s. On a real connection, each item also pays one network round trip. These measurements do not include a phone, the network, or the time to save an item in the local queue.

Also change the last sentence of Section VI-A (Limitations): "We have not yet carried out a usability study, a field trial, or latency measurements on phones over a real network." becomes:

> We have not yet carried out a usability study or a field trial, and the response times were measured on a laptop without a network, not on phones.

- [ ] Step 11b done.

---

## 13. Step 12. New subsection V-E: comparison with related systems

**Reviewer 3:** state the novelty compared with [3] (our earlier paper) and ISO/IEC 18013-5, with a comparison table.
**Where:** a new subsection after V-D (Software Testing), titled **E. Comparison with Related Systems**.

> Table 7 compares iPermit with ISO/IEC 18013-5 [5], the main standard for mobile driving licenses. The standard is stronger in two areas: license data can be verified offline, and it is signed by the issuer. iPermit covers what the standard leaves out, namely license application and approval, violations, demerit points, fines, appeals and offline violation recording. The two approaches complement each other, and signed tokens that can be verified offline, as in the standard, are part of our future work. Compared with our earlier work [3], which presented the proposed system and a facial recognition prototype, this paper reports a working mobile application, web dashboard and backend. It adds encrypted template storage with a signed audit log, a rolling 12-month demerit scheme with fines and appeals, an explainable behavior analyzer, and offline violation recording with duplicate-safe synchronization.

**TABLE 7. COMPARISON WITH ISO/IEC 18013-5**

| Aspect | ISO/IEC 18013-5 [5] | iPermit |
|---|---|---|
| Type | International standard for mobile driving licenses | Working prototype of a licensing and enforcement platform |
| License presentation | The phone shares license data with a reader over short-range links (NFC, Bluetooth, QR) | QR code checked by the server |
| Offline verification | Yes, signed data can be checked without a network | No, the QR token needs the server |
| Data authenticity | Signed by the issuer | Checked by the server; the token is not signed |
| Face check | A portrait is shared so the reader can compare it | Face matched with the enrolled template; the officer confirms |
| Privacy | The holder chooses which data to share | Encrypted templates and an audit log; no selective sharing |
| License issuance | Not covered | Application, document upload, administrator approval |
| Points, fines, appeals | Not covered | Demerit points, fines, appeals, automatic suspension and reinstatement |
| Offline violation recording | Not covered | Local queue with duplicate-safe sync |

**Authors must check before submitting:**
- The statements about what [3] already contained. Remove anything from the "What is new" sentence that [3] already described.
- The ISO column is based on the standard's published scope, not a full reading. Check the "Not covered" cells against its scope section.

- [ ] Step 12 done.

---

## 14. Step 13. New Section VI: Limitations and Ethical Considerations

**Reviewers 1, 2, 3:** a standalone Limitations section, a threat model, and an ethics and data-protection subsection.
**Where:** after Section V and before the Conclusion.

**VI. LIMITATIONS AND ETHICAL CONSIDERATIONS**

**A. Limitations**

> iPermit is a prototype, and its results should be read with these limits in mind. The face results come from two public celebrity datasets, not from Sri Lankan drivers, so they do not show field performance. The one-to-many search was tested only with galleries of up to 50 people, and its false positive rate grows with gallery size, so the results do not transfer to a national database. There is no liveness detection, so a printed or displayed photo could be shown to the camera, and the officer's manual confirmation is the only protection. Automatic violation detection is not built, so violations are recorded by officers. Push notifications and the SQLite offline queue were not tested on a device, payments are simulated, and the points, fine amounts and risk thresholds are initial values, not validated ones. We have not yet carried out a usability study, a field trial or latency measurements.

**B. Threat Model**

> Table 8 lists the main threats we identified, the current state of the prototype, and the planned improvement.

**TABLE 8. THREAT MODEL OF THE CURRENT PROTOTYPE**

| Threat | Current state | Planned improvement |
|---|---|---|
| QR code replay | The QR token is random but not signed, and it needs the server to check it. A screenshot works until the token expires. | Short-lived or signed tokens that can be verified offline |
| Photo spoofing | No liveness detection; the officer confirms identity | Liveness detection |
| Lost or stolen officer phone | The offline queue is not encrypted | Encrypt the local queue |
| Theft of the master key | The key is stored as an environment variable | A key management service or hardware security module |
| Audit log tampering | The hash chain and signatures detect edits, but deleting the last entries is not detected | Store the latest hash outside the database |
| Privacy of incident photos | Location data is removed, but faces and number plates are not blurred | Automatic blurring |

**C. Ethics and Data Protection**

> Face templates are biometric personal data and are sensitive under the Personal Data Protection Act [17]. The prototype limits the risk in four ways. Templates are encrypted and kept apart from the main database. The audit log never stores biometric data. A face match never replaces the officer's decision. An administrator who deletes a driver also erases that driver's template. Three things are still missing and are needed before real use: informed consent at registration, a defined retention period, and a way for drivers to request deletion themselves.
>
> The evaluation used only publicly available images of public figures, taken from LFW and a Kaggle dataset, and it used them for research only. The terms of both datasets should be checked before the images are shared again. No real driver photos were used in the evaluation.
>
> Fairness is not yet assessed. The false reject rate was higher on the Bollywood dataset (7.1%) than on LFW (1.4%), and we did not analyze results by group. A false reject sends the driver to a manual check, so the cost falls on drivers. Before deployment we plan to test with a consented sample of Sri Lankan drivers, report the false accept and false reject rates by sex, age group and ethnic group, and adjust the threshold if the gaps are too large. Manual confirmation and the appeals process stay in place as safeguards.

**Authors must confirm:**
- "No real driver photos were used in the evaluation." Confirm this is true.
- The consent, retention and self-service deletion gaps are real (checked in the code: there is no consent screen, no retention policy and no driver self-delete).

- [ ] Step 13 done.

---

## 15. Step 14. Conclusion (VII) and Future Work (VIII)

**Conclusion.** Replace the whole paragraph with this (the numbers now come from the no-CLAHE run, and the sentence "The Bollywood dataset has not yet been tested without CLAHE" is removed):

> iPermit is a working prototype that combines digital licenses, face verification, demerit points, explainable behavior analysis, offline-first violation recording and encrypted storage of biometric templates. At the 0.42 threshold, the false accept rate was 0.002% on LFW and 0.003% on the Bollywood dataset, with false reject rates of 1.4% and 7.1% respectively. These numbers were obtained with the deployed configuration, without CLAHE, which lowered the false reject rate on both datasets compared with CLAHE enabled. Overall, iPermit was developed and tested as a working prototype, and it shows the potential to improve driving license management and traffic law enforcement.

**Future Work.** Replace the whole old section (it becomes **VIII**, after the Conclusion VII). The old last sentence ("make the system available to a wider range of users…") is removed because it was not a research plan.

> Future work follows the limitations described in Section VI. First, we will evaluate face verification and one-to-many search with a consented sample of Sri Lankan drivers and with larger galleries, and report error rates by sex, age group and ethnic group. Second, we will strengthen security by adding liveness detection, signed QR tokens that can be verified offline (following ISO/IEC 18013-5 [5]), an encrypted offline queue, and a key management service or hardware security module for the master key. Third, we will test the offline queue and push notifications on real devices, and measure response times. Fourth, we plan to build automatic violation detection, which is not part of the current prototype. Finally, we will run a usability study or a simulated roadside trial with police officers, and explore integration with national digital payment and licensing platforms.

- [ ] Step 14 done.

---

## 16. Step 15. References in IEEE format

Select all old reference entries and replace them with the list below (it is already in the **new numbering** from step 1).

1. Information and Communication Technology Agency of Sri Lanka (ICTA), "Digital government strategy 2020–2024," ICTA, Colombo, Sri Lanka, [YEAR]. [Online]. Available: https://www.icta.lk/icta-assets/uploads/2021/06/01.-Digital-Government-Strategy.pdf (accessed [DATE]).
2. National Council for Road Safety, "Annual report 2023," Ministry of Transport, Colombo, Sri Lanka, 2023. [Online]. Available: https://www.parliament.lk/uploads/businessdocs/english/23685_english_2026-06-11.pdf (accessed [DATE]).
3. B. R. Vindyani, B. R. G. S. Sandaruwan, I. S. Jayasinghe, and S. Wijewardhana, "Design and evaluation of an AI-based virtual driving license system with facial recognition prototype for driver identification in Sri Lanka," in *Proc. 1st Int. Symp. HIRS*, Nov. 19–21, 2025, p. 119.
4. A. Alymbaeva, "Evaluation of the project 'Improvement of driver licensing system in the Lao PDR'," UNESCAP, Bangkok, Thailand, 2024. [Online]. Available: https://repository.unescap.org/bitstreams/f0961705-788c-4de7-bf66-54da058923a4/download (accessed [DATE]).
5. *Personal Identification—ISO-Compliant Driving Licence—Part 5: Mobile Driving Licence (mDL) Application*, ISO/IEC Standard 18013-5:2021, 2021.
6. W. Zhao, R. Chellappa, P. J. Phillips, and A. Rosenfeld, "Face recognition: A literature survey," *ACM Comput. Surv.*, vol. 35, no. 4, pp. 399–458, 2003, doi: 10.1145/954339.954342.
7. J. Deng, J. Guo, N. Xue, and S. Zafeiriou, "ArcFace: Additive angular margin loss for deep face recognition," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2019, pp. 4690–4699.
8. J. Deng, J. Guo, E. Ververas, I. Kotsia, and S. Zafeiriou, "RetinaFace: Single-shot multi-level face localisation in the wild," in *Proc. IEEE/CVF Conf. Comput. Vis. Pattern Recognit. (CVPR)*, 2020, pp. 5203–5212.
9. J. Johnson, M. Douze, and H. Jégou, "Billion-scale similarity search with GPUs," *IEEE Trans. Big Data*, vol. 7, no. 3, pp. 535–547, 2021.
10. Q. Liu and E. M. Albina, "Application of face recognition technology in mobile payment," in *Proc. IEEE 12th Int. Conf. RFID Technol. Appl. (RFID-TA)*, 2022, pp. 217–219, doi: 10.1109/RFID-TA54958.2022.9924028.
11. G. B. Huang, M. Ramesh, T. Berg, and E. Learned-Miller, "Labeled faces in the wild: A database for studying face recognition in unconstrained environments," Univ. Massachusetts, Amherst, MA, USA, Tech. Rep. 07-49, 2007.
12. *Information Technology—Biometric Presentation Attack Detection—Part 3: Testing and Reporting*, ISO/IEC Standard 30107-3:2017, 2017.
13. M. Wang and N. Li, "A hierarchical network-based method for predicting driver traffic violations," *IEEE Access*, vol. 12, pp. 121280–121290, 2024, doi: 10.1109/ACCESS.2024.3450935.
14. C. Rudin, "Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead," *Nat. Mach. Intell.*, vol. 1, no. 5, pp. 206–215, 2019.
15. M. Kleppmann, A. Wiggins, P. van Hardenberg, and M. McGranaghan, "Local-first software: You own your data, in spite of the cloud," in *Proc. ACM Int. Symp. New Ideas, New Paradigms, Reflections Program. Softw. (Onward!)*, 2019, pp. 154–178.
16. R. Fielding, M. Nottingham, and J. Reschke, "HTTP semantics," Internet Eng. Task Force (IETF), RFC 9110, Jun. 2022.
17. *Personal Data Protection Act, No. 9 of 2022*, Parliament of the Democratic Socialist Republic of Sri Lanka, Colombo, Sri Lanka, 2022.
18. K. Zuiderveld, "Contrast limited adaptive histogram equalization," in *Graphics Gems IV*, P. S. Heckbert, Ed. Boston, MA, USA: Academic Press, 1994, pp. 474–485.
19. M. Dworkin, "Recommendation for block cipher modes of operation: Galois/Counter Mode (GCM) and GMAC," Nat. Inst. Standards Technol., Gaithersburg, MD, USA, NIST Spec. Publ. 800-38D, Nov. 2007.
20. E. Barker, "Recommendation for key management: Part 1—General," Nat. Inst. Standards Technol., Gaithersburg, MD, USA, NIST Spec. Publ. 800-57 Part 1 Rev. 5, May 2020.
21. S. Josefsson and I. Liusvaara, "Edwards-curve digital signature algorithm (EdDSA)," Internet Eng. Task Force (IETF), RFC 8032, Jan. 2017.
22. Kaggle, "100 Bollywood celebrity faces," dataset by havingfun. [Online]. Available: https://www.kaggle.com/datasets/havingfun/100-bollywood-celebrity-faces (accessed Oct. 20, 2026).

**After pasting:**
1. Make the words between `*asterisks*` **italic** (proceedings, journal and book titles, standard titles), then delete the asterisks.
2. Fill in the placeholders: **[YEAR]** in entry 1 (the year on the ICTA strategy cover), and **[DATE]** in entries 1, 2 and 4 (the day each link was last opened).
3. **Click every URL** in entries 1, 2 and 4. The old list had spaces and missing hyphens in them. If one fails, copy the address from the browser.
4. **Entry 3:** the author names are kept as in the old entry [22] ("I. S. Jayasinghe", "S. Wijewardhana"), but the paper header uses "J.P.I.S. Jayasinghe" and "R.H.R.S. Wijayawardhana". Match entry 3 to how the proceedings print the names, and make the header consistent with it.
5. **Not verified online:** entries 9, 10, 13 and 14 (details kept from the old list). Check them on the publisher's page.
6. IEEE journal entries normally include the month. Add it if the template asks.

- [ ] Step 15 done.

---

## 17. Step 16. Small fixes (no reviewer asked for exact text)

- [ ] Spell **"Offence" as "Offense"** everywhere (American spelling, consistent with "behavior").
- [ ] Define **EARS** (Easy Approach to Requirements Syntax) at its first use in Section III-A.
- [ ] Related Work 2.1 and 2.3: fix the sentence fragments (a sentence that starts without a verb).
- [ ] "has been predicted [13]" and "was not verified at the highest level" (IV-E): rewrite as complete sentences.
- [ ] Section references: after the new subsections, "V-C" (Software Testing) is now **V-D**. Search for any text that says "Section V-C" or "V-D".
- [ ] Author names: make the header, the acknowledgement and entry [3] spell the supervisor and co-author names the same way.
- [ ] Layout: the datasets table (Table 3) must sit in Section V-A next to its caption, not in IV-F. Check each caption is next to its table.
- [ ] The typo "horizoncampus" (reviewers 1 and 2) and the figure-number reference "Fig. 3" in the old text: search and correct.
- [ ] **Offline queue storage (reviewer 2).** In Section IV-F ("Offline recording"), add this sentence after the one that describes saving the violation locally:

  > On the phone the queue is stored in SQLite; the browser build used for testing keeps it in localStorage. The queue is not encrypted.

  (Source: `mobile/src/lib/offline-queue.ts` uses `expo-sqlite`; `offline-queue.web.ts` uses `localStorage`.)
- [ ] **Response to reviewers.** The finished table is in `docs/paper/RESPONSE_TO_REVIEWERS.md`. Submit it with the revised manuscript if CMT allows an extra file.

---

## 18. Reviewer requests and where each one is answered

| Reviewer request | Answered in | Status |
|---|---|---|
| Re-run biometric evaluations on the deployed config (no CLAHE) for both datasets | V-A, Tables 3 and 4, V-B, Table 5 | **Done** |
| 1:N identification evaluation | V-C, Table 6 | **Done** |
| DET/ROC curve to justify the 0.42 threshold | V-A, Fig. 5 (and optional Fig. 6) | **Done** |
| Fix swapped table captions, CLAHE reading, 1,367 vs 1,385 | Steps 2, 9, 10 | **Done** |
| 0.194 / 0.209 EER vs 0.42 threshold unexplained | V-A paragraph after Table 4 | **Done** |
| State novelty vs [3] and ISO/IEC 18013-5, with a comparison table | Introduction, V-E, Table 7 | **Done** |
| Move unbuilt features (violation detection) to Future Work | Step 6, VI-A, VIII | **Done** |
| Settle the demerit model (annual vs rolling) | Already **rolling 12 months** in the paper (IV-C and Fig. 3) | **Done** (check no text still says "annual") |
| Risk analyzer precedence and badge tiers defined exactly | IV-D, Table 2 | **Done** |
| Standalone Limitations section | Section VI-A | **Done** |
| Ethics and data protection (consent, licensing, retention, fairness, threat model) | Section VI-B, VI-C, Table 8 | **Done** |
| localStorage vs SQLite caveat | VI-A and Table 8 (the offline queue was not tested on a device and is not encrypted) | **Done** |
| Stronger security (signed QR/mDL, liveness, KMS/HSM) | Listed as limits in VI and as plans in VIII. **Not built.** | **Planned only** |
| IEEE-format references, correct citation order | Steps 1 and 15 | **Done** |
| Language editing and typos | Steps 3 and 16 | **Partly** (a native-speaker read-through is still advised) |
| Small usability or field study, with latency figures | **Not done.** Needs real testers and measurements. Stated honestly in VI-A and VIII. | **Open** |
| All changes clearly highlighted | Section 0 | **Open until the file is submitted** |

---

## 19. Where the numbers come from (for checking)

| Item | File |
|---|---|
| Verification tables and counts (no CLAHE) | `docs/evaluation/results_no_clahe/results_tables.md`, `metrics.json` |
| Same, with CLAHE (the old run, used in Table 5) | `docs/evaluation/results/results_tables.md`, `metrics.json` |
| Paired 1,367-image CLAHE test | `docs/evaluation/results/clahe_ablation.md` |
| 1:N identification results | `docs/evaluation/results_no_clahe/identification_1n.md` (script: `docs/evaluation/identification_1n.py`) |
| DET figures | `docs/evaluation/results_no_clahe/fig_det_curve.png`, `fig_identification_det.png` |
| Risk rules and badge formula | `backend/app/core/behaviour.py`, `backend/app/services/badge_service.py` |
| Re-running the evaluation | `docs/evaluation/face_evaluation.ipynb` (set `USE_CLAHE = False`; run in Google Colab with a T4 GPU) |
| Draw.io figure sources | `docs/paper/figures/*.drawio` |

All verification numbers were checked against the raw score files.
The evaluation used public celebrity photos (LFW and a Kaggle Bollywood set), **not** Sri Lankan drivers. Never describe the results as field performance.

---

## 20. Final checklist before submitting

- [ ] No "CLAHE was used in the evaluations" sentence remains, and no number from the old with-CLAHE run appears outside Table 5.
- [ ] Table numbers run 1 to 8 in order of first mention, and every "Table N" in the text points to the right table.
- [ ] Figure numbers run 1 to 5 (6 if used) in order, and each caption sits next to its figure.
- [ ] Citations first appear in order [1], [2], [3], …, and the reference list has 22 entries.
- [ ] The text "violation detection" appears only in Section VI-A and Section VIII.
- [ ] No text says the demerit points reset each year.
- [ ] All new or changed text is highlighted or tracked.
- [ ] [YEAR] and [DATE] placeholders are filled in, and the URLs open.
- [ ] The page limit and the template rules (figure width, fonts) are met.
- [ ] The email's deadline and upload steps have been read and followed.
