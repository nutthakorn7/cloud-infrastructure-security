# Lesson Plan — Local 09: Monitoring with CloudTrail, CloudWatch and EventBridge

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson07b-cloudtrail-monitoring`](../../labs/lesson07b-cloudtrail-monitoring/) |
| First, in AWS Academy | Cloud Security Foundations Module 6 and Lab 6.1, *Monitoring and Alerting with CloudTrail and CloudWatch* |
| When | Homework from Tue 16 Feb 2027. There is no Week 17 class. If you can, finish Module 6 and Lab 6.1 before the class on Tue 23 Feb 2027. Finish all AWS Academy Cloud Security Foundations modules and labs by Tue 2 Mar 2027 |
| Time for the local work | about 75 minutes for Lab 6.1, then 45–60 minutes for Local 09 |
| Rooms | C5R1 does Part 2 · C5R2 does Part 1 |
| Points | 6 (Technical 5 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 8 Mar 2027, 23:59. Classroom closes then; no late work. |
| Hand in | Local09 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 17 deck](../../slides/weekly-bridges/output/Week17_Cloud_Course_Bridge.pptx) |

## What you practise

- Explain what CloudTrail, CloudWatch and EventBridge each do.
- Explain what an aggregation key is and why the choice matters.
- Compare two ways to count failed logins.
- Say when an alert that runs is not good enough.

## Before you start

- Read Module 6 and do Lab 6.1.
- Read the Week 17 concept bridge in the lab README.
- Part 2 only: check Docker before Tue 23 Feb 2027, so you can still ask in the last teaching class.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| 10 min | Question 1 | Start both apps (`:8111` and `:8112`) |
| 25 min | Questions 2 and 3 | 2a: README steps 3 and 4 |
| 10 min | Question 4 | README step 5 |
| 15 min | Question 5, then turn in | 2b in plain words, then turn in |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | Your loop commands, the responses of both apps, and the attempt number of the first alert |
| 2b | 3–4 short sentences in plain words |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The apps remember every attempt until they restart. The README shows how to start again.
- The lab counters have no time limit. A real CloudWatch alarm counts inside a period.
- In the lab you type the source IP yourself. Real CloudTrail records it.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson07b-cloudtrail-monitoring/README.md) and [worksheet](../../labs/lesson07b-cloudtrail-monitoring/worksheet.md)
- CloudTrail, CloudWatch and EventBridge documentation (links in the lab README)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
