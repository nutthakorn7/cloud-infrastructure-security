# Lesson Plan — Local 05: Load balancing and Auto Scaling under load

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson06-load-balancing-autoscaling`](../../labs/lesson06-load-balancing-autoscaling/) |
| First, in AWS Academy | Cloud Foundations Module 10 and its load balancing and Auto Scaling lab |
| When | Week 09 (Tue 12 Jan 2027). Finish at home in Week 10; there is no Week 10 class |
| Time for the local work | about 55 minutes |
| Rooms | C5R1 does Part 1 · C5R2 does Part 2 |
| Points | 7 (Technical 6 / Interdisciplinary 1), out of the 60 Local points |
| Due | Mon 18 Jan 2027, 23:59. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local05 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 09 deck](../../slides/weekly-bridges/output/Week09_Cloud_Course_Bridge.pptx) |

## What you practise

- Explain how a load balancer, a target group and an Auto Scaling Group work together.
- Explain what the minimum and maximum size are for.
- Explain what "Denial of Wallet" means.
- Test an endpoint that adds servers, and compare a vulnerable version with a fixed version.

## Before you start

- Study Module 10 and do its Knowledge Check.
- Do the AWS lab in the Week 09 class.
- Part 2 only: Docker Desktop works. Build the images the day before if you can.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| 10 min | Questions 1 and 2 | Start both apps (`:8109` and `:8110`) and read `/status` |
| 15 min | Question 3 | 2a: README Step-by-step, vulnerable app |
| 15 min | Question 4 | 2a: the fixed app, without a key and with a key |
| 15 min (at home) | Question 5, then turn in | 2b and 2c, then turn in |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Five short answers |
| 2a | Your loop command, the call numbers you saw, and the responses of both apps |
| 2b | 3–4 short sentences in plain words |
| 2c | A short answer |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The apps remember every call until they restart. The README shows how to start again.
- The lab adds servers at once and never removes them. Real Auto Scaling takes time and also scales in.
- There is no real load balancer in the lab.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson06-load-balancing-autoscaling/README.md) and [worksheet](../../labs/lesson06-load-balancing-autoscaling/worksheet.md)
- Elastic Load Balancing and EC2 Auto Scaling documentation; OWASP API4:2023 Unrestricted Resource Consumption
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
