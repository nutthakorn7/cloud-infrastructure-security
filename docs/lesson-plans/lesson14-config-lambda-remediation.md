# Lesson Plan — Local 10: AWS Config and Lambda remediation

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson14-config-lambda-remediation`](../../labs/lesson14-config-lambda-remediation/) |
| First, in AWS Academy | Cloud Security Foundations Module 7 and Lab 7.1, *Remediating an Incident by Using AWS Config and Lambda* |
| When | Week 18, the last teaching class (Tue 23 Feb 2027). Do Local 10 after this class. Tue 2 Mar 2027 is a mock exam in the normal class time; details will follow |
| Time for the local work | 45–60 minutes |
| Rooms | C5R1 does Part 2 · C5R2 does Part 1 |
| Points | 6 (Technical 5 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 8 Mar 2027, 23:59. Classroom closes then; no late work. |
| Hand in | Local10 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 18 deck](../../slides/weekly-bridges/output/Week18_Cloud_Course_Bridge.pptx) |

## What you practise

- Explain what an AWS Config rule does and where Lambda fits.
- Compare an allowlist and a denylist.
- Test a remediation function and check what it really changed.
- Read a short AI-made function and trace it by hand.

## Before you start

- Study Module 7 and do Lab 7.1 in class.
- Part 2 only: Docker Desktop works and your copy of the repo is up to date.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| Class, 100 min | 10 briefing · 75 Lab 7.1 · 10 check the result · 5 feedback | The same |
| At home, 10 min | Question 1 | Start both apps (`:8115` and `:8116`) |
| At home, 20 min | Questions 2 and 3 | 2a: README Step-by-step, vulnerable app, then fixed app |
| At home, 15 min | Question 4 | 2b: trace the function by hand |
| At home, 10 min | Question 5, then turn in | 2c in plain words, then turn in |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | Your three requests to each app, and the complete responses |
| 2b | The flaw in the function and what it really does |
| 2c | 3–4 short sentences in plain words |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The lab has no real AWS Config and no real Lambda. You call `/remediate` yourself.
- The security group in the lab is a small list in memory. A real rule has more fields.
- Do not change security groups outside the AWS lab steps.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson14-config-lambda-remediation/README.md) and [worksheet](../../labs/lesson14-config-lambda-remediation/worksheet.md)
- AWS Config documentation (rules, remediation); Lambda documentation; EC2 documentation (security group rules)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
