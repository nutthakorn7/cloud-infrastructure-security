# Lesson Plan — Local 06: IAM policy evaluation

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson07-iam-policy-evaluation`](../../labs/lesson07-iam-policy-evaluation/) |
| First, in AWS Academy | Cloud Security Foundations Modules 1–3 and Lab 3.1, *Using Resource-Based Policies to Secure an S3 Bucket* |
| When | Week 11 (Tue 19 Jan 2027, IAM ideas) and Week 12 (Tue 26 Jan 2027, Lab 3.1) |
| Time for the local work | 60–90 minutes |
| Rooms | C5R1 does Part 2 · C5R2 does Part 1 |
| Points | 8 (Basic 1 / Technical 6 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 1 Feb 2027, 23:59. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local06 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO1, CLO2, CLO3 |
| Slides | [Week 11 deck](../../slides/weekly-bridges/output/Week11_Cloud_Course_Bridge.pptx) · [Week 12 deck](../../slides/weekly-bridges/output/Week12_Cloud_Course_Bridge.pptx) |

## What you practise

- Tell an identity-based policy, a resource-based policy and a role trust policy apart.
- Follow a request: who asks, for what action, on which resource.
- Compare a vulnerable bucket policy with a fixed one. Check both unwanted and intended requests.
- Check an AI-made policy before you trust it.

## Before you start

- Study Modules 1–3.
- Finish Lab 3.1 before you answer.
- Part 2 only: Docker Desktop works and your copy of the repo is up to date.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| Week 11 class | 10 shared responsibility · 25 users, roles and trust · 45 guided policy trace · 20 review | The same |
| Week 12 class | 10 briefing · 60 Lab 3.1 · 20 local case · 10 review | The same |
| After class | Questions 1–5 | 2a: README Step-by-step (`:8107` and `:8108`), then 2b and 2c |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | Your whole command and the responses of both apps |
| 2b | The flaw in the policy and what the policy really allows |
| 2c | 3–4 short sentences in plain words |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The lab is a small simulation, not AWS IAM. It has no explicit Deny, no permissions boundary and no S3 Block Public Access.
- The lab gives a role token without checking who you are. Real AWS STS checks.
- A token stops working when the app restarts, and it works on one app only.
- Do not put real credentials or signed URLs in your evidence.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson07-iam-policy-evaluation/README.md) and [worksheet](../../labs/lesson07-iam-policy-evaluation/worksheet.md)
- IAM User Guide (policy evaluation logic, Principal element, principal tags); S3 User Guide (Block Public Access)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
