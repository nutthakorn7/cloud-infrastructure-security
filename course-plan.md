# Cloud Infrastructure & Security (02005097) — Course Plan

> **Teaching status: prepared for the 18-week Classroom delivery (15 teaching classes and one
> mock exam session). Research status: protocol review pending before data from the revised
> assessment is used in confirmatory analysis.**
> This is the third arm of the preregistered study
> (`software-security/instructor/research/preregistration.md` §3, where this course is named
> "Cloud Infra & Security"). Read this whole file before touching any lesson: the AWS Academy
> baseline and original local assessment make this course different from its two sibling repos.
> The old per-student flag/CTFd deployment is retained as historical work, not a prerequisite
> for teaching. See [Open / not yet done](#open--not-yet-done) for research follow-up.

## Why this course is structurally different from its two siblings

`software-security` and `security-cryptography` are both from-scratch, fully-owned 19-week
courses: every lab, every assessment, every line of teaching material is ours. This course is
not that. It **wraps AWS Academy's official, licensed Cloud Foundations + Cloud Security
Foundations curriculum** — 1 credit, ~15 lessons, run mostly through AWS Academy's own guided
labs (inside those two courses; there is no separate Learner Lab course), Knowledge Checks, and
exams. Per the existing course's own reflection notes
(`Lesson 15 ~ reflection.pdf`, read from the source Drive folder), **40% of the final grade is
AWS-graded assignments** (6 Cloud Foundations items + 7 Cloud Security Foundations items),
identical in content for every student regardless of section.

Two facts settle how this course has to be built:

1. **Licensing (confirmed, not inferred).** The AWS Academy challenge-lab PDF
   (`Lesson13~Challenge (Cafe) lab...pdf`) carries an explicit footer: *"This work may not be
   reproduced or redistributed, in whole or in part, without prior written permission from
   Amazon Web Services, Inc."* — so **no AWS Academy file (pptx/pdf/zip) is ever copied into this
   repo**, public or private. This restricts AWS's own expression only, not our right to teach
   the same topics (IAM, S3, KMS, VPC, CloudTrail, security-group remediation) or write original
   assessments about them. If any AWS Academy source file is ever needed for instructor reference,
   it stays in the source Google Drive folder — never in `instructor/` or anywhere in this repo.
2. **Co-ownership.** The course is co-taught with Shinya Oyama (owner of the source material);
   he has agreed to the full controlled crossover protocol as preregistered (2 sections,
   counterbalanced AIR-Sec/Conventional blocks, student data collected under the study's IRB).
   The user teaches both sections solo this term, so **instructor is not confounded with
   treatment condition** — no `(1|instructor)` term needed in the analysis beyond what's already
   in `preregistration.md` §6.

## The shared-baseline resolution

Because ~40% of the grade runs on AWS's own auto-graded machinery, that portion **cannot** be the
manipulated variable — it's identical for every student in every section already. So:

- **Shared baseline (same for both sections, both blocks, untouched):** the AWS Academy guided
  labs themselves (inside the two AWS Academy courses), their Knowledge Checks, and their
  auto-grading. This is "the full teaching" every student gets, matching preregistration §3's
  framing ("both sections get the full teaching — only the assessment format ... differs").
- **The manipulated layer (this is what AIR-Sec vs Conventional actually varies):** an
  **assessment artifact bolted onto specific lesson topics**, built entirely by us, never touching
  an AWS file:
  - **AIR-Sec condition (delivery revision 2026-11-11):** a reproducible lab trace or other
    evidence submitted through Classroom + at least one of Audit-the-AI / EiPE / Prompt Problem +
    a viva spot-check. Public Docker flags are shared demonstration markers, not personal tokens.
  - **Conventional condition:** a standard take-home worksheet question on the same topic, no
    flag requirement, no AI-resilience layer.
  - Both arms assess the **same underlying concept** the AWS lab already taught that lesson —
    we are not re-teaching AWS's content, we are adding an assessment layer on top of it.

This means the DV story stays clean: `learning gain`, `planted-error detection`, etc. are measured
against **our** layer, and the shared AWS-graded 40% is a controlled-equal covariate, not part of
the IV. Worth flagging explicitly in the paper/analysis as a documented deviation from a
fully-authored course (see `preregistration.md` §8 — anything not preregistered in this much
detail is exploratory unless amended).

**Research change to resolve before analysis/publication:** removing per-student lab flags changes
the AIR-Sec assessment artifact described in the original study plan. Record the effective date,
check the approved protocol and consent materials, and obtain any required amendment before
treating data from this version as the originally specified intervention. Classroom submissions
and viva remain the attribution evidence; the public marker alone never counts as proof.

## Lesson topic map (confirmed from source material, not copied)

Read directly from Shinya's own troubleshooting/correction notes for each AWS lab (not the AWS
files themselves) — these are the *topics*, described in our own words:

| Lesson | AWS topic (ours to assess, not to copy) | Kind | Block | Dir |
|---|---|---|---|---|
| 1–3 | AWS Academy Modules 1–3 (Intro, security fundamentals, IAM/access-securing concepts) + Knowledge Checks | **CONCEPTUAL ✅** | 1 | `lesson01-03-aws-fundamentals-intro` |
| 4 | Cloud Foundations Module 6 EC2 portion and AWS EC2 lab; local SSRF → instance-role credential theft | **HYBRID ✅** | 1 | `lesson04-ec2-lambda-beanstalk` |
| 5–6 | Week 5: Module 6 Lambda/Elastic Beanstalk practice and S3-site concepts; Week 6: Module 7 storage, AWS EBS lab and local S3 public-write investigation | **LAB ✅** | 1 | `lesson05-s3-static-site-lambda-sns` |
| — | Load balancing & auto-scaling under load (Cloud Foundations Lab 6) | **HYBRID ✅** | 1 | `lesson06-load-balancing-autoscaling` |
| 7 | IAM privilege escalation — identity-based vs. resource-based policy conflicts (assume-role to reach a bucket the identity policy alone doesn't permit) | **LAB ✅** | 2 *(was 1; see below)* | `lesson07-iam-policy-evaluation` |
| 7 (same lesson, 2nd topic) | Week 17 AWS Module 6/Lab 6.1 monitoring (security-group change example); after-class Local 09 failed-login aggregation simulation | **HYBRID ✅** | 2 | `lesson07b-cloudtrail-monitoring` |
| 10 | VPC networking — public/private subnets, NAT gateway, security groups vs. network ACLs | **HYBRID ✅** | 2 | `lesson10-vpc-networking` |
| 11 | S3 server-side encryption with KMS — envelope encryption, key-disable blast radius | **CONCEPTUAL ✅** | 2 | `lesson11-kms-envelope-encryption` |
| 13 | Weeks 7–8: Cloud Foundations Module 8/RDS lab, then Module 9; original S3 supplement teaches versioning, lifecycle and replication for Local 04. The older Cloud Architect “Cafe” challenge lab is source context only and is not assigned. | **CONCEPTUAL ✅** | 1 *(was 2; see below)* | `lesson13-s3-versioning-lifecycle-replication` |
| 14 | AWS Config + Lambda auto-remediation of a non-compliant security group | **HYBRID ✅** | 2 | `lesson14-config-lambda-remediation` |
| 15 | Reflection / wrap-up (existing AWS-graded mock exams) | — | — | n/a |

All 10 topics are built and Docker-verified where applicable (every LAB/HYBRID lesson has a real
`docker compose up` → `exploit.py` run captured in its own README; every CONCEPTUAL lesson has
personalized Audit-the-AI variants fact-checked against AWS's own public documentation). Ports
8104–8117 are allocated across the LAB/HYBRID labs — confirmed non-colliding.

Block assignment follows `preregistration.md` §3's table for this course: **Section A = Block 1
AIR-Sec / Block 2 Conventional; Section B = reversed.** Lessons 1–5 + Lab6/Load-Balancing = Block
1; Lessons 7(monitoring)/10/11/13/14 = Block 2. (Lesson 7's *two* topics split across blocks
deliberately — the IAM topic anchors Block 1's LAB week, the monitoring topic is Block 2 HYBRID.)
*Superseded for Lessons 7 (IAM) and 13 on 2026-10-31: blocks now follow the half of term (below).*

**Section mapping — randomised before term, as `preregistration.md` §3 requires.** Drawn once on
2026-10-31 18:54:30 +07:00 (before Week 1 on 3 Nov 2026) with Python
`secrets.choice(["C5R1", "C5R2"])`:

| Room | Section | Block 1 | Block 2 |
|---|---|---|---|
| **C5R2** | **A** | AIR-Sec | Conventional |
| **C5R1** | **B** | Conventional | AIR-Sec |

**Blocks follow the half of term (owner decision, 2026-10-31).** Block 1 = Local 01–05 (Weeks 1–10),
Block 2 = Local 06–10 (Weeks 11–18), so the arms switch once, at Week 11. The Classroom runs the
lessons in AWS Academy order, which puts two of them in the other half from the lesson list above:
Lesson 13 (S3 versioning/replication, Local 04, Weeks 7–8) is now **Block 1**, and Lesson 7's IAM
topic (Local 06, Weeks 11–12) is now **Block 2**, so Block 1's LAB anchor is Lesson 5 alone.
`preregistration.md` §3 defines a block as "a set of topics/weeks (e.g., first vs second half)";
the move of these two lessons still goes in the OSF amendment, with the dose note. Each Local post
in Classroom opens with the Part each room does.

**The term has 18 Tuesdays, not 20 (owner decision, 2026-11-01).** Both rooms' calendar runs
3 Nov 2026–2 Mar 2027, so the planned Weeks 19–20 fold into Weeks 17–18, with the local parts of
Local 09 and Local 10 done outside class, and the course closes in the last class. Late-work vivas
after the last class are arranged outside class. The institutional syllabus still plans 20 weeks
(2,000 minutes).

**Schedule change (owner decision, 2026-12-15).** There is no class on Tue 29 Dec 2026 or Tue
5 Jan 2027 (midterm period; the written midterm is Mon 28 Dec 2026). Week 09 meets Tue 12 Jan 2027.
Week 10 has no meeting: Cloud Foundations completion and its Course Assessment are homework.
Weeks 11–16 move one week later (19 Jan–23 Feb 2027). Weeks 17 and 18 merge into the last class on
Tue 2 Mar 2027, which runs AWS Lab 7.1 and starts Local 10; Security Module 6, AWS Lab 6.1 and
Local 09 become homework released on 23 Feb. Local due dates (Mon 23:59): Local 04 4 Jan,
05 18 Jan, 06 1 Feb, 07 15 Feb, 08 1 Mar, 09 8 Mar, 10 8 Mar. Local 09 now closes at its due time
with no late window ("Close submissions after due date" is on), like Local 10. Class time falls to
16 × 100 minutes: Block 1 has 9 meetings (Weeks 1–9) and Block 2 has 7 (Weeks 11–16 and 2 Mar),
so include this dose imbalance in the protocol review.
*Superseded in part on 2027-01-01: the next block replaces the lines here about the Week 16 class
on 23 Feb, the homework release on 23 Feb, the last class on 2 Mar and the meeting count.*

**Schedule change (owner decision, 2027-01-01).** Teaching ends on Tue 23 Feb 2027. Tue 2 Mar 2027
is a mock exam in the normal class time. This block replaces the last-class lines of the
2026-12-15 block above. The rest of that block still holds: no class on 29 Dec 2026 or 5 Jan
2027, Week 09 on 12 Jan 2027, Week 10 as homework, the Local due dates, and Local 09 closing at
its due time.

- **Week 15 class, Tue 16 Feb 2027 (date unchanged):** Security Module 5 and AWS Lab 5.1. The last
  15 minutes are a short debrief, the key words, and the homework briefing for Weeks 16 and 17.
- **Week 16 has no class meeting.** The KMS key ideas (Week 16 slides) and Local 08 are homework
  from Tue 16 Feb 2027. In the 2026-12-15 plan this was a class on Tue 23 Feb 2027.
- **Week 17 has no class meeting, as before.** Its homework (Security Module 6, AWS Lab 6.1 and
  Local 09) now starts on Tue 16 Feb 2027 (was 23 Feb). Students are told: "If you can, finish
  Module 6 and Lab 6.1 before the class on Tue 23 Feb 2027." This is an aim, not a deadline.
- **Week 18 class moves to Tue 23 Feb 2027 (was Tue 2 Mar 2027). It is the last teaching class:**
  Security Module 7, AWS Lab 7.1 in class, the start of Local 10, and the course closing.
- **Tue 2 Mar 2027 is a mock exam in the normal class time** (C5R1 12:40, C5R2 14:35), with no new
  teaching. Details will follow.
- **Due dates do not change** (all 23:59): Local 08 Mon 1 Mar 2027; Local 09, Local 10 and the
  Security Foundations Course Assessment Mon 8 Mar 2027. Local 09 and Local 10 still close at the
  due time. Students still finish all AWS Cloud Security Foundations modules and labs by Tue
  2 Mar 2027.
- **Meeting count:** class time falls to 15 teaching classes × 100 minutes (was 16). Block 1 has 9
  (Weeks 1–9) and Block 2 has 6 (Weeks 11–15 and Week 18), plus one mock exam session on Tue
  2 Mar 2027, which is not a teaching class. Include this larger dose imbalance in the protocol
  review.

**Time reduction (owner decision, 2026-11-11).** Deliver the course in the scheduled meetings;
do not add make-up classes or present the after-class Local work as supervised minutes.
Since 2026-12-15 the Week 17 plan below is homework, not a class. Since 2027-01-01 that homework
starts on Tue 16 Feb 2027, and the Week 18 plan runs on Tue 23 Feb 2027, the last teaching class
(in the 2026-12-15 plan it ran on Tue 2 Mar 2027, which is now a mock exam session).
Week 17 uses 10 minutes of briefing, 75 minutes for AWS Lab 6.1, and 15 minutes for
event/alert verification and debrief. After class, students study Security Module 8,
complete the Security Foundations Course Assessment by Mon 8 March 2027, 23:59 (moved from 2 March
on 23 December 2026, when Lab 7.1 was planned for the class on 2 March; the 8 March date did not
change on 2027-01-01),
and spend about 45–60 minutes on Local 09. The accessible AWS Academy teaching view did not
display a due date for that assessment on 11 November 2026; check the current LMS availability
and any learner-specific deadline before the Week 17 Draft is posted.
Week 18 uses 10 minutes of briefing, 75 minutes for AWS Lab 7.1, 10 minutes for
security-group verification and key misconceptions, and 5 minutes for verbal feedback and
closure. After class, students spend
about 45–60 minutes on Local 10. The official Excel syllabus remains read-only and still
describes the earlier 20-meeting plan; the change in delivery (since 2027-01-01: 15 teaching
classes and one mock exam session) should be recorded through the
institution's own syllabus process, without claiming the outside-class work as class time.

## All 10 lesson topics — built and verified

- **CONCEPTUAL — "AWS Fundamentals Audit-the-AI"** (`lesson01-03-aws-fundamentals-intro/`):
  worksheet-only, 4 personalized variants on Shared Responsibility Model / IAM default-deny /
  root-user hygiene / MFA, each fact-checked against AWS's own public docs.
- **HYBRID — "SSRF → Instance-Role Credential Theft"** (`lesson04-ec2-lambda-beanstalk/`): a
  simulated EC2 instance-metadata endpoint leaked via an unrestricted URL-fetch feature
  (CWE-918); fixed version blocks internal/metadata-shaped URLs. Lambda and Elastic Beanstalk
  are taught in Week 5; Local 02 does not assess them.
- **LAB — "Public-Write Bucket Policy"** (`lesson05-s3-static-site-lambda-sns/`): a static-site
  bucket policy that mistakenly grants `PutObject` to `Principal: "*"` alongside the intended
  `GetObject`, letting anonymous callers deface the site. Lambda+SNS stays conceptual.
- **HYBRID — "Load Balancing & Auto-Scaling Under Load"**
  (`lesson06-load-balancing-autoscaling/`): an unauthenticated, unthrottled "generate load"
  endpoint that forces a simulated Auto Scaling Group to max capacity — a Denial-of-Wallet
  attack (CWE-400). ALB/target-group concepts stay conceptual.
- **LAB — "IAM Policy Evaluation"** (`lesson07-iam-policy-evaluation/`): the identity-based-vs-
  resource-based policy conflict Shinya's own Lab 3.1 notes describe (devuser can't reach
  bucket3 via identity policy alone; an overly-broad **resource-based** policy with an unscoped
  `Principal` grants it anyway). CWE-284/CWE-668-class misconfiguration.
- **HYBRID — "Wrong Aggregation Key Defeats Alerting"** (`lesson07b-cloudtrail-monitoring/`): a
  failed-login monitor that keys its counter by `(source_ip, username)` instead of `source_ip`
  alone, so a password-spray attack (rotating usernames from one IP) never triggers an alert.
  EventBridge/SNS subscription mechanics stay conceptual.
- **HYBRID — "NACL Rule-Ordering Shadow"** (`lesson10-vpc-networking/`): a broad allow-all rule
  at a low rule-number shadows an intended deny-all at a higher number (NACLs evaluate in
  ascending rule-number order, first match wins — confirmed against AWS's own VPC docs). NAT
  gateway / security-group-vs-NACL comparison stays conceptual.
- **CONCEPTUAL — "KMS Envelope Encryption Audit-the-AI"** (`lesson11-kms-envelope-encryption/`):
  4 personalized variants on S3 SSE-KMS envelope encryption and key-disable blast radius, each
  fact-checked word-for-word against AWS's own SSE-KMS documentation.
- **CONCEPTUAL — "S3 Replication Misconception Audit-the-AI"**
  (`lesson13-s3-versioning-lifecycle-replication/`): 4 personalized variants, including the
  confirmed-false claim that enabling cross-region replication auto-backfills pre-existing
  objects (it only applies to new objects/versions going forward).
- **HYBRID — "Inverted Allowlist Auto-Remediation"** (`lesson14-config-lambda-remediation/`): a
  security-group auto-remediation function with an inverted allowlist condition that revokes the
  *allowed* ports and leaves a dangerous port (e.g. SSH from `0.0.0.0/0`) open — a silent,
  no-error failure mode.

Every LAB/HYBRID lesson was independently Docker-built, exploited, and torn down for real
(`docker compose up -d --build` → `exploit.py` → captured PASS output → `docker compose down`);
several builds caught and fixed a real bug in their own first draft during this verification
step (documented in each lesson's own README). No AWS Academy file content was referenced or
copied in any of the ten.

## Research instruments — status

- **Legacy per-student flag/CTFd work:** `instructor/seed_flags.py`, `check_flag_keys.py`, and
  `platform-build/` were built and verified for the earlier design. The current public-repo labs
  use shared demonstration markers and grade request/response evidence, explanation, and viva;
  they do not require a challenge host, personal `.env`, or published challenge images.
- **`instructor/research/pre-post-test.md` (H3) and `planted-error-bank.md` (H2) — built.** Same
  methodology as the sibling instruments (parallel forms, proctoring protocol, scoring formulas)
  ported verbatim; only item content differs, mapped to this course's 10 lesson topics. Every
  technical claim in every item was verified against AWS's own public documentation (see each
  file's own Verification log) — not one is untested assertion. Before confirmatory use, run a
  pilot (3–5 students), obtain Shinya's review, inspect item statistics, and check cross-course
  difficulty equivalence (flagged in both files' verification logs as an open risk unique to having
  three parallel instruments).
- **H4 (engagement/motivation) survey + engagement telemetry + integrity instrument — reused
  as-is from `software-security/instructor/research/{surveys.md, engagement-telemetry.md,
  integrity-instrument.md}`.** These are genuinely course-agnostic (no lesson-specific content) —
  confirmed `security-cryptography` does not duplicate them either. No course-specific file
  needed here.

## ⚠️ The "dose" problem — needs a decision before this arm is confirmatory, not just built

Raised to the user directly, recorded here so it isn't lost: in the other two courses, the
AIR-Sec vs. Conventional manipulation covers the **entire** assessment for a block. Here, ~40% of
the grade (AWS's auto-graded labs/knowledge-checks) is **identical across both conditions** — only
the assessment layer this repo builds varies. That means:

1. **The treatment dose is a smaller fraction of total assessment here than in the other two
   arms** — this arm's effect size is likely attenuated relative to a uniform-dose design, and
   `preregistration.md` §5's power analysis was not computed separately for this structure.
2. **This is currently undocumented in the actual preregistration** — it's a note in this file,
   not an amendment to `preregistration.md` itself. If this arm is meant to be a full confirmatory
   arm (as agreed), the OSF registration needs an explicit amendment describing the shared-baseline
   structure and its effective date. The term has started, so do not describe a future
   amendment as prospective for data already collected. Check the approved protocol and consent,
   document the timing, and classify affected analyses accordingly.

This does not block teaching. It changes the analysis framing for this arm's results. The owner
chose to continue teaching with evidence and viva while pausing research use until the approved
protocol and any amendment requirements are checked.

## Open / not yet done

- Check the approved research protocol and consent against the revised evidence/viva assessment,
  shared AWS baseline, and 10-week/8-week block doses (since 2027-01-01: 9 class meetings in
  Block 1 and 6 teaching classes in Block 2); record the effective dates and complete
  any required amendment before using affected data for confirmatory analysis.
- Pilot and review the H2/H3 instruments as described above before making confirmatory claims.

The legacy third challenge host and CTFd image catalog are outside the current teaching path.

## Repo visibility — public

Same as `software-security` and `security-cryptography` — no AWS content will ever be in this
repo (see the licensing section above), so there's no blocker to matching the other two courses'
convention. The repository is public at
<https://github.com/nutthakorn7/cloud-infrastructure-security>. Keep AWS Academy files out of it.
