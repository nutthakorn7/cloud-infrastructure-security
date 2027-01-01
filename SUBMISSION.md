# How to Do & Submit Work

**Platforms:** **AWS Academy** (the AWS modules, guided labs + Knowledge Checks, inside the AWS
Academy courses: Cloud Foundations in Weeks 1–10, Cloud Security Foundations from Week 11 — provided
through Classroom) + **Google Classroom** (our worksheets, evidence, grades). All offensive work is on the two
approved sandboxes only — see [ETHICS.md](ETHICS.md).

> **How this course is graded (read once):** ~40% of your grade is AWS Academy's own auto-graded
> lab activities + Knowledge Checks — identical for everyone, run on AWS's machinery. The
> layer *we* author and grade on top is the **local Docker labs + worksheets + Audit-the-AI** in this
> repo. Both matter; this page covers how to submit **our** layer.

---

## One-time setup (Lesson 1)
1. Join the **Google Classroom** (code given in class) and accept the **AWS Academy** course
   invite posted there.
2. Install **Docker Desktop** + Git, then get this course's repo — the local add-on
   labs all begin with `cd labs/lessonNN-…`, so you need it on your own machine:
   ```bash
   git clone https://github.com/nutthakorn7/cloud-infrastructure-security.git
   cd cloud-infrastructure-security
   ```
   Each add-on lab is then `docker compose up`. Before each lab, run `git pull` in that folder to get
   the newest version; each lab's README shows the steps. If you already made a GitHub fork, use
   GitHub's **Sync fork** button and then `git pull` in your local fork. You do not need to fork
   again. Keep answers in the Classroom Answer Sheet, not in the course repository.
3. Confirm you can open your AWS Academy course, start a lab there and reach the AWS console.

---

## Per-lesson — how to do & submit

**Do it (in order):**
1. **AWS first:** complete that lesson's real **AWS Academy module + Knowledge Check** in your
   AWS Academy course: Cloud Foundations in Weeks 1–10, Cloud Security Foundations from Week 11.
   The AWS guided labs are inside these courses. There is no separate Learner Lab course to open.
   In these labs you learn the real AWS console and services. AWS grades this part.
2. **Then the local add-on lab:** start the week's lab (`cd labs/lesson<NN>-…`, then `docker compose
   up`; see that lab's README) and answer the **worksheet** (`labs/lesson<NN>…/worksheet.md`): for each
   task record the **payload/command**, the **result**, and a short **mitigation**. The worksheet
   decides the form of the evidence: pasted text (the command and the response) or a **screenshot**.
   Conceptual lessons have no Docker lab. They use the **Audit-the-AI** exercise instead of an exploit.
3. Record the exact request or command and the vulnerable and fixed results. A `FLAG{…}` in a
   local simulation is a shared demonstration marker, not a personal token or graded proof.

**Submit → Google Classroom:**
| Part | What |
|------|------|
| Worksheet | your answers on that Local's **Answer Sheet** when Classroom gives you a copy of one (from Local 02): fill in the copy and click Turn in, no PDF needed. Otherwise the completed worksheet exported to **PDF** (screenshots embedded) |
| Evidence | the complete request/response pair, relevant state before and after, and your own explanation; follow that Local's worksheet |

**File name (PDF submissions only):** `LocalNN_StudentID.pdf` (e.g. `Local01_65123456.pdf`). `NN` is
the number of the **Local** assignment in Classroom, which is not the lesson folder number (see the
table below). For **Local 01**, make a copy of the attached Answer Sheet, fill it in and download it as
this PDF. A Local whose Answer Sheet Classroom copies for you needs no PDF. The Answer Sheets are in
English; you may still answer in Thai or English.
**Deadline:** use the date and time on the Classroom assignment (Asia/Bangkok). Local 01–08 are
due on the Monday shown in Classroom (Local 04: **Mon 4 Jan 2027, 23:59**, moved off the midterm
day). Local 09 and Local 10 are both due and close **Mon 8 Mar 2027, 23:59**; there is no
late-submission window for either.
**Grading:** the 6-criterion rubric on each Local assignment in Classroom, worth the points in the
table below; the AWS Knowledge Checks are graded by AWS.

**Which Local is which lab, and what it is worth:**
| Classroom assignment | Lab folder | Points (of 60) | Basic / Technical / Interdisciplinary |
|---|---|---|---|
| Local 01 | `labs/lesson01-03-aws-fundamentals-intro` | 4 | 2 / 1 / 1 |
| Local 02 | `labs/lesson04-ec2-lambda-beanstalk` | 7 | 0 / 6 / 1 |
| Local 03 | `labs/lesson05-s3-static-site-lambda-sns` | 7 | 0 / 6 / 1 |
| Local 04 | `labs/lesson13-s3-versioning-lifecycle-replication` | 4 | 1 / 2 / 1 |
| Local 05 | `labs/lesson06-load-balancing-autoscaling` | 7 | 0 / 6 / 1 |
| Local 06 | `labs/lesson07-iam-policy-evaluation` | 8 | 1 / 6 / 1 |
| Local 07 | `labs/lesson10-vpc-networking` | 7 | 0 / 6 / 1 |
| Local 08 | `labs/lesson11-kms-envelope-encryption` | 4 | 1 / 2 / 1 |
| Local 09 | `labs/lesson07b-cloudtrail-monitoring` | 6 | 0 / 5 / 1 |
| Local 10 | `labs/lesson14-config-lambda-remediation` | 6 | 0 / 5 / 1 |
| **Total** | | **60** | **5 / 45 / 10** |

Each rubric criterion is marked Very Good (full marks), Good (75%) or Fail (0). Basic comes from
criterion 1, Technical from the average of criteria 2–4 and Interdisciplinary from the average of
criteria 5–6. Where a Local's Basic is 0, criterion 1 is feedback only. The late rule below is
applied to the points you earn.

---

## Knowledge Checks & quizzes
- Weekly **knowledge checks run inside the AWS Academy courses** (part of the licensed
  curriculum) — there is no separate quiz file to submit for those.
- Any additional in-class quiz is posted in Classroom at quiz time; the form **is** the submission.

## Term work / capstone
- If a capstone or write-up is assigned, submit it via **Google Classroom** with an **AI-tool usage
  disclosure** (state how you used any AI tool — search, code, translate — "None" is valid).

---

## Rules for every submission
- **Name + Student ID** on every file; labs are individual unless a task says otherwise.
- **AI-tool disclosure** on worksheets/reports.
- **Late (Local 01–08):** 10% of the score you earned is taken off for every 24 hours (or part of
  24 hours) after the due time, down to 0 after 10 days. Submit what you have.
- **Late work needs a viva:** a late worksheet is marked only after you explain it to the
  instructor in a short viva. After the last teaching class (Tue 23 Feb 2027), you and the
  instructor agree a time for this viva outside class. Feedback is given in Classroom after late
  work is marked.
- **Local 09 and Local 10** close at their due time, **Mon 8 Mar 2027, 23:59**. Late work is not
  accepted for these two.
- **Extensions:** for illness or a documented technical failure, tell the instructor (before the
  deadline if you can). Extensions are decided case by case.
- These rules cover the local worksheets only. For AWS Academy items, check the course deadline
  in Classroom and any due date shown in the LMS. If the LMS shows no due date, follow Classroom;
  if the two dates differ, ask the instructor before the deadline. **Knowledge Checks** use the
  highest LMS-recorded score, **labs** use the latest LMS-recorded submission, and **Course
  Assessments** use the first assessed attempt.

---

## Academic Integrity & Anti-Cheating

This is a security course — we practice the same rigor on your own work. Assume your submission is checked.

- **Local lab markers are shared.** A `FLAG{…}` shown by a public Docker lab is a demonstration
  marker. It does not establish who ran the lab and is never sufficient evidence by itself.
- **The worksheet decides the evidence.** Each Local's worksheet says what evidence to give. When
  it asks for the command and the response as text, paste the text on the Answer Sheet: no
  screenshot and no stamp are needed. The stamp rule below applies only when a worksheet asks for
  a screenshot.
- **Your screenshots must show you.** A screenshot given as evidence must include a terminal running `printf '%s | %s | ' "$(whoami)" '<YOUR-STUDENT-ID>'; date '+%F %T %Z'` **in
  the same image as the evidence**. When the evidence is a browser page, a DevTools panel or a
  rendered response, put that terminal **beside the browser and capture the whole screen** — a
  cropped window carries nothing that identifies you, and the lab's own output is
  byte-identical for the whole cohort *by design*, so the stamp is the only thing that makes
  the shot yours. Generic or borrowed screenshots are not accepted.
- **Random live checks.** You may be asked to **reproduce a task or explain your fix live**. Answers
  you can't explain in your own words score zero.
- **Explain, don't copy.** Reflection and Audit-the-AI questions are graded on *your* reasoning about
  *your* results.

**Allowed:** discussing concepts, helping a classmate debug their *own* setup, using AI tools **if disclosed**.
**Not allowed:** sharing answers/screenshots, copying a write-up, touching anyone else's AWS Academy lab.

Violations follow the [ethics & academic-integrity policy](ETHICS.md), the AWS Academy terms, and
KOSEN's conduct process.
