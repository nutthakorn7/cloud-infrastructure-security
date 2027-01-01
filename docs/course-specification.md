# Course Specification — Cloud Infrastructure & Security

Outcome-based (OBE) specification for **this repository's teaching layer**, which sits on top of a
licensed AWS Academy curriculum. Read §2 before anything else: this course is structurally unlike
its two sibling courses, and the specification has to be honest about which part of the grade this
repository actually controls.

> **Fill before submission.** Fields marked ⬚ are institution-specific and are not recorded here:
> programme, room, grading scale, and the programme's PLO list.

---

## 1. Course identification

| Field | Value |
|---|---|
| Course title | Cloud Infrastructure & Security |
| Course code | 02005097 |
| Credits | 1 |
| Level | Undergraduate |
| Baseline curriculum | AWS Academy **Cloud Foundations** + **Cloud Security Foundations** (~15 lessons), delivered through AWS Academy's own guided labs (inside these two courses), Knowledge Checks and auto-graded assessments |
| This repository | 10 original add-on lessons (45–60 min each; one 60–90 min) layered onto specific AWS lesson topics |
| Instructors | Nutthakorn Chalaemwongwan · Shinya Oyama (co-taught) |
| Semester / Year | AY2026S2 |
| Programme | ⬚ |

## 2. How this course is put together — and what this specification covers

Roughly **40% of the final grade is AWS-graded** (6 Cloud Foundations items + 7 Cloud Security
Foundations items), identical for every student in every section. That portion is the *shared
baseline*: AWS teaches it, AWS grades it, and nothing in this repository alters it.

What this repository adds is an **assessment layer bolted onto specific lesson topics**, written
entirely from scratch:

- a reproducible request/response or configuration artefact submitted through the student's
  Classroom account and checked in a live viva, and
- at least one AI-resilient task (*Audit the AI*, *Explain-in-Plain-English*, or *Prompt Problem*).

**Licensing constraint (confirmed, not inferred).** The AWS Academy materials carry an explicit
no-reproduction footer. **No AWS Academy file is ever copied into this repository.** The lessons
here describe the same *topics* — IAM, S3, KMS, VPC, CloudTrail, security-group remediation — in
our own words, with our own runnable simulations. This is a legal boundary, not a style preference;
see [course-plan.md](../course-plan.md) §"Licensing".

**Simulation, not emulation.** The add-on labs are small local Flask services that stand in for AWS
behaviour so students can exploit and fix something without an account. Where a simulation
simplifies a service, the lesson says so explicitly, so that no one leaves with a wrong model of
the real service.

## 3. Course learning outcomes (CLOs)

These are the outcomes of **this repository's layer**. The AWS Academy baseline carries its own
objectives, which this specification does not restate or claim.

| # | Outcome | Bloom |
|---|---|---|
| **CLO1** | **Apply the shared-responsibility model** to a named AWS service: state precisely what AWS secures, what the customer must secure, and how that split shifts between IaaS and managed services. | Analyse |
| **CLO2** | **Demonstrate** the misconfiguration classes this course covers — instance-role credential theft via SSRF, public bucket policy, identity-vs-resource policy evaluation gaps, blind monitoring, network ACL vs security-group confusion, key-management blast radius, non-compliant security groups — against a controlled local target, and explain the mechanism. | Apply / Analyse |
| **CLO3** | **Apply the correct control** for each — least-privilege policy, Block Public Access, KMS envelope encryption, subnet segmentation, CloudTrail/CloudWatch alerting keyed to the real threat shape, Config rules with remediation — and verify empirically that the original attack fails. | Create / Evaluate |
| **CLO4** | **Evaluate** cloud-security advice and configuration produced by others, including AI-generated answers, against AWS's documented behaviour, and communicate the finding plainly. | Evaluate |
| **CLO5** | **Practise** within the ethical and account boundaries of the sandbox, and produce evidence of their own work that withstands scrutiny. | Apply / Value |

## 4. CLO → assessment alignment

| Assessment | Owner | Weight | CLO1 | CLO2 | CLO3 | CLO4 | CLO5 |
|---|---|---|:--:|:--:|:--:|:--:|:--:|
| AWS Academy graded items (Knowledge Checks, labs, exams) | AWS | 40% | ● | | ● | | |
| Add-on lesson worksheets (this repository, Local 01–10) | Us | 60% | ● | ● | ● | ● | ● |
| Reproducible lab evidence and viva | Us | part of the worksheet mark | | ● | ● | | ● |
| *Audit the AI* / *EiPE* / *Prompt Problem* | Us | part of the worksheet mark | ● | | | ● | |

The 40/60 split and the Local 01–10 point values are recorded in
[SUBMISSION.md](../SUBMISSION.md). The 60-point Local layer uses Basic 5 / Technical 45 /
Interdisciplinary 10, as detailed in §8.

## 5. CLO → PLO mapping

⬚ Replace with the programme's outcomes. **I** = Introduced, **R** = Reinforced, **M** = Mastered.

| CLO | ⬚ PLO1 | ⬚ PLO2 | ⬚ PLO3 | ⬚ PLO4 |
|---|:--:|:--:|:--:|:--:|
| CLO1 Shared responsibility | R | I | | |
| CLO2 Misconfiguration exploitation | M | R | | |
| CLO3 Applying the control | M | M | | R |
| CLO4 Evaluation & communication | | | M | |
| CLO5 Ethics & evidence | | | R | M |

## 6. Lesson schedule

Each row is an add-on session that follows the corresponding AWS Academy lesson. **Kind** follows
the repository's own classification: LAB = runnable vulnerable/fixed pair; HYBRID =
smaller demonstrable exploit plus conceptual material; CONCEPTUAL = analysis without Docker.

| AWS lesson | Add-on topic | Kind | Block | Lab folder | CLOs |
|---|---|---|:--:|---|---|
| 1–3 | AWS fundamentals, security basics, IAM access concepts | CONCEPTUAL | 1 | `labs/lesson01-03-aws-fundamentals-intro` | 1, 4 |
| 4 | EC2 instance roles, Lambda, Elastic Beanstalk — SSRF → instance-role credential theft | HYBRID | 1 | `labs/lesson04-ec2-lambda-beanstalk` | 2, 3 |
| 5 | S3 static hosting + Lambda/SNS — public-write bucket policy | LAB | 1 | `labs/lesson05-s3-static-site-lambda-sns` | 2, 3 |
| Lab 6 | Load balancing & auto-scaling under load | HYBRID | 1 | `labs/lesson06-load-balancing-autoscaling` | 2, 3 |
| 7 | IAM privilege escalation — identity vs. resource policy evaluation | LAB | 2 | `labs/lesson07-iam-policy-evaluation` | 1, 2, 3 |
| 7 (2nd topic) | AWS Module 6/Lab 6.1 monitoring as homework from Tue 16 Feb 2027 (no Week 17 meeting since 2026-12-15; start moved from 23 Feb on 2027-01-01); local failed-login aggregation case after the lab | HYBRID | 2 | `labs/lesson07b-cloudtrail-monitoring` | 2, 3 |
| 10 | VPC networking — subnets, NAT, security groups vs. network ACLs | HYBRID | 2 | `labs/lesson10-vpc-networking` | 2, 3 |
| 11 | S3 SSE-KMS — envelope encryption and key-disable blast radius | CONCEPTUAL | 2 | `labs/lesson11-kms-envelope-encryption` | 1, 4 |
| 13 | Weeks 7–8: Cloud Foundations Module 8/RDS lab, then Module 9; original S3 supplement for Local 04 versioning, lifecycle and replication (older “Cafe” challenge is not assigned) | CONCEPTUAL | 1 | `labs/lesson13-s3-versioning-lifecycle-replication` | 1, 4 |
| 14 | AWS Config + Lambda auto-remediation of a non-compliant security group | HYBRID | 2 | `labs/lesson14-config-lambda-remediation` | 2, 3 |
| 15 | AWS-graded reflection / wrap-up | — | — | *(no add-on)* | — |

Block assignment follows the preregistration: **Section A** = Block 1 AIR-Sec / Block 2
Conventional; **Section B** = the reverse. Blocks follow the half of term (2026-10-31): Block 1 = Weeks 1–10,
Block 2 = Weeks 11–18 (the term calendar has 18 Tuesdays; the planned Weeks 19–20 fold into Weeks
17–18, 2026-11-01; the number of class meetings is in the next paragraph), which puts Lesson 13 in
Block 1 and Lesson 7 (IAM) in Block 2. Section A = C5R2,
Section B = C5R1 (random draw, `course-plan.md`).

The institutional syllabus still describes 20 × 100 minutes. The approved delivery calendar had
18 × 100-minute Tuesday meetings; after the 2026-12-15 schedule change it had 16 (no class on
29 Dec 2026, 5 Jan 2027 or in Week 10, and Weeks 17–18 merged into 2 Mar 2027). Since the
2027-01-01 schedule change it has 15 teaching classes: 9 in Block 1 (Weeks 1–9) and 6 in Block 2
(Weeks 11–15 and Week 18). The last teaching class is Week 18 on Tue 23 Feb 2027 (Security
Module 7, AWS Lab 7.1, course closing). Tue 2 Mar 2027 is a mock exam session in the normal class
time, with no new teaching; details will follow. Week 16 (KMS key ideas, Local 08) and Week 17
(Security Module 6, AWS Lab 6.1, Local 09) have no class meeting and are homework from Tue 16 Feb
2027. No make-up meetings are planned. Security Module 8 and its
Course Assessment are outside-class Academy work; Local 08 and Local 09 (homework from Tue 16 Feb
2027) and Local 10 (released in the Tue 23 Feb 2027 class, done after it) each take about 45–60
minutes outside class. These activities are not counted as additional class minutes. Due dates
did not change on 2027-01-01: Local 08 Mon 1 Mar 2027; Local 09, Local 10 and the Course
Assessment Mon 8 Mar 2027, all 23:59. See [course-plan.md](../course-plan.md) for the
reduced-time delivery decision and final submission dates. The institutional workbook is
read-only in this project.

## 7. Teaching and learning methods

- **AWS Academy lab first, add-on second.** Students complete the real AWS Academy guided lab
  first — that is where the AWS console, its UI and its guard-rails are learned. The add-on then
  attacks and fixes the same idea locally, without an account, so the security reasoning is
  exercised rather than the click-path.
- **Attributable evidence.** Public Docker labs use shared demonstration markers. The student's
  Classroom submission contains the complete commands, before/after results, and explanation;
  a live spot-check tests whether the student can reproduce and explain the result. Conceptual
  lessons may still use assigned planted-error variants.
- **AI-resilient assessment.** Every add-on carries at least one of *Audit the AI*, *EiPE* or
  *Prompt Problem* — cloud security is a domain where AI answers are fluent and frequently wrong
  about specifics such as policy-evaluation order or what a scanner can actually parse.
- **Explicit simplification notices.** Where a local simulation departs from real AWS behaviour,
  the lesson says so in the same paragraph.

## 8. Assessment criteria and grading

The AWS-graded portion (40 of 100 points) is scored by AWS. This layer is the other 60 points,
split as in the syllabus: Basic 5 / Technical 45 / Interdisciplinary 10. Each Local is marked on
the syllabus's 6-criterion rubric, attached to its Classroom assignment, at Very Good = 1,
Good = 0.75, Fail = 0. Criterion 1 gives Basic, the mean of criteria 2–4 gives Technical and the
mean of criteria 5–6 gives Interdisciplinary, each multiplied by that Local's weight (table in
[SUBMISSION.md](../SUBMISSION.md); instructor-approved 2026-11-01), then the late rule applies.
The lab evidence and viva are integrity controls and count as evidence when the rubric is applied.
Letter-grade bands follow the institution's scale: ⬚.

## 9. Verification of student achievement

- Every add-on lesson has an instructor-held answer key, reviewed against the published worksheet
  whenever lesson content changes.
- Public Docker flags are shared demonstration markers and never prove who ran a lab. Compare the
  full request/response pair and use a live spot-check where attribution is in doubt.
- The control ("fixed") application's behavior must be assessed by its response and state, not
  by the presence or absence of a marker; the monitoring lab intentionally emits one on alert.
- Attainment is reviewed at the end of term by mapping this layer's scores back to §4; the
  AWS-graded 40% is reported separately, as it is identical for all sections by construction.

## 10. Resources

- This repository: 10 add-on lessons with runnable local targets.
- AWS Academy courses Cloud Foundations and Cloud Security Foundations, with their guided labs
  (the baseline curriculum) — accessed through AWS, never mirrored here. There is no separate
  Learner Lab course.
- Docker Desktop on the student's own machine for every add-on lab.
- Rules of engagement: [ETHICS.md](../ETHICS.md) · Submission: [SUBMISSION.md](../SUBMISSION.md)

## 11. Academic integrity and AI policy

AI assistants are permitted and are assessed directly through the *Audit the AI* tasks. What is
graded is the student's own understanding, checked through evidence and viva. Submitting a
configuration or explanation a student cannot reproduce is an
academic-integrity matter under ⬚ (institutional policy).

---

*Lesson plans that instantiate this specification: [`docs/lesson-plans/`](lesson-plans/).*
