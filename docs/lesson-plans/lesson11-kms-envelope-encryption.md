# Lesson Plan — Local 08: S3 encryption with AWS KMS

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson11-kms-envelope-encryption`](../../labs/lesson11-kms-envelope-encryption/) |
| First, in AWS Academy | Cloud Security Foundations Module 5 and Lab 5.1 |
| When | Week 15 class (Tue 16 Feb 2027, Lab 5.1). Week 16 has no class: Local 08 is homework from Tue 16 Feb 2027 |
| Time for the local work | 45–60 minutes, no Docker |
| Rooms | C5R1 does Part 2 · C5R2 does Part 1 |
| Points | 4 (Basic 1 / Technical 2 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 1 Mar 2027, 23:59. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local08 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO1, CLO4 |
| Slides | [Week 15 deck](../../slides/weekly-bridges/output/Week15_Cloud_Course_Bridge.pptx) · [Week 16 deck](../../slides/weekly-bridges/output/Week16_Cloud_Course_Bridge.pptx) · [Week 16 Workshop Supplement](../../slides/workshop-supplements/README.md) |

## What you practise

- Follow the keys when S3 stores an object with SSE-KMS.
- Explain what envelope encryption is and why it is used.
- Compare disabling a KMS key and deleting it.
- Check a confident text about encryption against the AWS pages.

## Before you start

- Study Module 5 and finish Lab 5.1. Keep your notes.
- Read the two Week 16 slide files: the Week 16 deck (the bridge deck) first, then the Week 16 Workshop Supplement. There is no Week 16 class, so you read them at home.
- You do not need Docker or the AWS console for Local 08.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| Week 15 class, 100 min (Tue 16 Feb 2027) | 10 briefing · 75 Lab 5.1 · 15 review and homework briefing | The same |
| At home, 15 min | Read the two Week 16 slide files and follow the keys | The same |
| At home, 35 min | Questions 1–4 | Find your variant, then 2a and 2b |
| At home, 10 min | Check with the AWS pages, then turn in | The same |

Do only the Part for your room. The times are a guide. Week 16 is homework from Tue 16 Feb 2027.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Four short answers |
| 2a | Your variant number, the wrong sentence, why it is wrong, the corrected sentence |
| 2b | 3–4 short sentences in plain words |
| 2c | Nothing to write. Your teacher may ask you this question in the class on Tue 23 Feb 2027 (during lab time), or at another time that you and your teacher agree. Not every student is asked. If you are not asked, you lose no marks |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- Do your own variant only. Find it with the last digit of your student ID.
- The passages in Part 2a are AI-style text written for this exercise. They are not AWS statements, so do not quote them as AWS advice. Check your correction against the AWS pages in the lab README.
- The worksheet states its assumptions. Real S3 has more options, for example S3 Bucket Keys.
- Do not disable or delete a real KMS key as an extra experiment. Follow the AWS lab steps only.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson11-kms-envelope-encryption/README.md) and [worksheet](../../labs/lesson11-kms-envelope-encryption/worksheet.md)
- AWS KMS documentation (envelope encryption, SSE-KMS for S3, deleting KMS keys)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
