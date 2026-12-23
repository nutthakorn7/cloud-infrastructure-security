# Lesson Plan — Local 02: EC2 instance roles and a "fetch this URL" feature

This is the short plan: what the lesson covers, when, and what to hand in. The instructor keeps the
detailed teaching plan offline. AWS Academy material is not copied here.

| Item | Plan |
|---|---|
| Course | Cloud Infrastructure and Security (02005097) |
| Lab folder | [`labs/lesson04-ec2-lambda-beanstalk`](../../labs/lesson04-ec2-lambda-beanstalk/) |
| First, in AWS Academy | Cloud Foundations Module 6 (EC2 part) and the lab *Introduction to Amazon EC2* |
| When | Week 04 |
| Time for the local work | 45–60 minutes |
| Rooms | C5R1 does Part 1 · C5R2 does Part 2 |
| Points | 7 (Technical 6 / Interdisciplinary 1), out of the 60 Local points |
| Due | As shown in Classroom. Late work: see [SUBMISSION.md](../../SUBMISSION.md). |
| Hand in | Local02 Answer Sheet copy in Classroom, then **Turn in** (no PDF) |
| Course outcomes | CLO2, CLO3 |
| Slides | [Week 04 deck](../../slides/weekly-bridges/output/Week04_Cloud_Course_Bridge.pptx) |

## What you practise

- Explain what an EC2 instance role is and what the Instance Metadata Service (IMDS) gives to a program.
- Test a "fetch this URL" feature and compare a vulnerable version with a fixed version.
- Name defenses for this kind of feature and say how you would check them.
- Explain why least privilege matters for a role.

## Before you start

- Finish the AWS EC2 lab in your own sandbox.
- Part 2 only: Docker Desktop works and your copy of the repo is up to date.

## Time plan

| Time | Part 1 | Part 2 |
|---|---|---|
| 10 min | Questions 1 and 2 | Start both apps (`:8104` and `:8117`) |
| 10 min | Question 3 | Send a normal request to both apps |
| 20 min | Questions 4 and 5 | 2a: README Step-by-step, vulnerable app, then fixed app |
| 15 min | Question 6 | 2b in plain words; get ready for 2c |

Do only the Part for your room. The times are a guide.

## What to hand in

| Task | What you write |
|---|---|
| Part 1 | Six short answers |
| 2a | Your request, and the complete responses of both apps |
| 2b | 3–4 short sentences in plain words |
| 2c | A short talk, under 2 minutes |

Use your own words, in Thai or English, and say if you used AI.

## Keep in mind

- The metadata service in this lab is a route in the same Flask app. It is not the real EC2 service.
- The URL inside your request is opened by the server, inside its container. Use the address from the README, not the port on your own computer.
- A `FLAG{…}` in this lab is the same for everyone. It earns no points by itself; your commands, results and explanation do.
- Use only the local lab on your own computer and your own AWS Academy sandbox ([ETHICS.md](../../ETHICS.md)).

## Read more

- Lab [README](../../labs/lesson04-ec2-lambda-beanstalk/README.md) and [worksheet](../../labs/lesson04-ec2-lambda-beanstalk/worksheet.md)
- EC2 documentation (instance metadata, IAM roles for EC2)
- [SUBMISSION.md](../../SUBMISSION.md) · [course specification](../course-specification.md)
