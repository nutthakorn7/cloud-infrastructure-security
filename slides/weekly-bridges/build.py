"""Build original, editable Cloud course bridges for Weeks 01–18.

These short decks accompany the licensed AWS Academy slide decks in Classroom.
They contain no AWS Academy slides or lab instructions.
"""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
import subprocess

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


HERE = Path(__file__).resolve().parent
LOGO = HERE.parent / "week07-08-s3-data-protection" / "kosen-kmitl-logo.png"
OUT = HERE / "output"

BG = RGBColor(245, 247, 250)
NAVY = RGBColor(16, 24, 40)
BLUE = RGBColor(0, 122, 194)
DARK_BLUE = RGBColor(0, 90, 145)
ORANGE = RGBColor(227, 82, 5)
GREY = RGBColor(94, 102, 115)
BORDER = RGBColor(213, 220, 228)
WHITE = RGBColor(255, 255, 255)

# Weeks whose class day moved in the 15 Dec 2026 schedule change (course-plan.md).
# 1 Jan 2027 change: teaching ends on Tue 23 Feb 2027. Week 16 has no class meeting,
# Week 18 (the last teaching class) moves from 2 Mar to 23 Feb, and Tue 2 Mar is a mock exam.
CLASS_DAYS = {9: date(2027, 1, 12), 11: date(2027, 1, 19), 12: date(2027, 1, 26), 13: date(2027, 2, 2), 14: date(2027, 2, 9), 15: date(2027, 2, 16), 18: date(2027, 2, 23)}
# Weeks with no class meeting: the footer shows this text instead of a class day.
NO_CLASS = {10: "No class · homework 12–18 Jan 2027", 16: "No class · homework 16 Feb–1 Mar 2027", 17: "No class · homework 16 Feb–8 Mar 2027"}

# Each bridge fills the course-specific gap between the AWS Academy deck and
# our own worksheet. The AWS module/lab remains the main teaching material.
WEEKS = [
    dict(n=1, title="Cloud concepts and responsibility", aws="Cloud Foundations · Modules 1–3", practice="Shared Responsibility discussion", local="Local 01 starts · C5R1 Part 1 / C5R2 Part 2", due="Local 01 due 16 Nov", concept=(
        ("AWS", "Secures the cloud infrastructure and its physical facilities."),
        ("Customer", "Controls data, IAM settings and the EC2 guest operating system."),
        ("Service choice", "Managed services shift some operating tasks to AWS. Check the service boundary.")),
        check="Who installs security updates on an EC2 guest OS?", before="Open the AWS modules and identify the service model.", during="Compare EC2 with a managed service, then begin your assigned Part.", after="Keep your Local 01 evidence and use the Week 02 submission guide."),
    dict(n=2, title="Cloud security and IAM", aws="Cloud Foundations · Module 4", practice="Identity and access check", local="Local 01 submission", due="Local 01 due 16 Nov", concept=(
        ("Implicit deny", "A new IAM user has no permissions until an applicable Allow grants them."),
        ("Scoped allow", "State the action and resource the identity needs for its work."),
        ("Explicit deny", "An applicable Deny overrides an Allow.")),
        check="What can a brand-new IAM user do before a policy grants access?", before="Review shared responsibility, root-user hygiene and MFA.", during="Trace one request through a simple IAM decision.", after="Submit only your assigned Local 01 Part in Classroom."),
    dict(n=3, title="VPC and traffic paths", aws="Cloud Foundations · Module 5", practice="Lab 2 · VPC networking", local="VPC diagram for later Local 07", due="No Local due this week", concept=(
        ("Subnet", "Place an instance in a subnet with a clear public or private purpose."),
        ("Route", "Trace the destination and next hop before claiming a path works."),
        ("Filter", "Check the security group on the instance traffic path.")),
        check="Can a public subnet alone make an instance reachable?", before="Open Module 5 and the Week 02 lab-entry guide.", during="Run the AWS VPC lab and draw one end-to-end traffic path.", after="Keep the diagram. Local 07 will reuse the network model."),
    dict(n=4, title="EC2 roles and URL fetching", aws="Cloud Foundations · Module 6 EC2 portion", practice="Lab 3 · Introduction to Amazon EC2", local="Local 02 starts · C5R1 Part 1 / C5R2 Part 2", due="Local 02 due 30 Nov", concept=(
        ("Instance role", "An EC2 app can receive temporary credentials without a key in its code."),
        ("Unsafe fetch", "A server that fetches any user URL can be asked to reach its own metadata path."),
        ("Control check", "Reject internal targets and confirm an intended fetch still works.")),
        check="Why is blocking only the literal metadata IP insufficient?", before="Open the EC2 slides and prepare Docker if you are assigned Part 2.", during="Complete the EC2 lab. C5R1: discuss Part 1. C5R2: run the local SSRF lab.", after="Submit the assigned Part in Local 02. Keep credentials out of the sheet."),
    dict(n=5, title="Lambda, Beanstalk and events", aws="Cloud Foundations · Module 6 remaining topics", practice="Lambda and Beanstalk formative activities", local="Local 03 preview · S3 lab in Week 06", due="Local 03 due 14 Dec", concept=(
        ("Trigger", "An event invokes a Lambda function when the configured condition occurs."),
        ("Publish", "The function can publish a message to an SNS topic."),
        ("Delivery", "Email subscription must be confirmed; Publish success alone does not prove receipt.")),
        check="Will a subscriber confirmed later receive an earlier SNS message?", before="Open the Lambda and Elastic Beanstalk sections of Module 6.", during="Try the formative activities and trace the Lambda-to-SNS path.", after="Review the Lambda/SNS example. Do the S3 lab and submit Local 03 after Week 06."),
    dict(n=6, title="Storage and S3 public write", aws="Cloud Foundations · Module 7", practice="Lab 4 · EBS", local="Local 03 · C5R1 Part 1 / C5R2 Part 2", due="Local 03 due 14 Dec", concept=(
        ("EBS", "A volume gives an EC2 instance block storage; use the AWS lab for the workflow."),
        ("Public read", "A website policy may permit anonymous reads of intended objects."),
        ("Public write", "An unintended PutObject permission lets an anonymous caller change content.")),
        check="Does a public website need anonymous PutObject?", before="Open Module 7 and the EBS lab. C5R2: prepare Docker.", during="Finish the EBS lab. C5R1: analyze Part 1. C5R2: test S3 policies locally.", after="Submit your Part in Local 03. C5R2 includes GET/PUT results."),
    dict(n=7, title="Databases and object history", aws="Cloud Foundations · Module 8", practice="Lab 5 · RDS; S3 supplement slides 1–3", local="Local 04 starts · C5R1 Part 1 / C5R2 Part 2", due="Local 04 due 28 Dec", concept=(
        ("RDS", "Use the AWS lab to distinguish database service tasks from customer tasks."),
        ("Versioning", "An overwrite creates a new full object version; the old one stays noncurrent."),
        ("Lifecycle", "Current and noncurrent versions need separate transition actions.")),
        check="Does S3 Versioning store a full prior object or only a difference?", before="Open Module 8 and the S3 supplement for Local 04.", during="Complete the RDS lab, then work through Versioning and Lifecycle examples.", after="Begin your assigned Local 04 Part. The recovery case continues in Week 08."),
    dict(n=8, title="Architecture and recovery", aws="Cloud Foundations · Module 9", practice="S3 supplement slide 4 · Replication", local="Local 04 · C5R1 Part 1 / C5R2 Part 2", due="Local 04 due 28 Dec", concept=(
        ("Live rule", "S3 replication handles eligible new and updated objects after configuration."),
        ("Existing data", "Use a separate Batch Replication job for objects that predate the rule."),
        ("Recovery test", "Check destination versions and run a restore, not only the rule settings.")),
        check="Does enabling live replication copy two years of existing objects?", before="Open Module 9 and the S3 supplement's recovery slide.", during="Map a source-to-destination recovery path.", after="Submit the assigned Local 04 Part with a coverage check."),
    dict(n=9, title="Scaling and cost exposure", aws="Cloud Foundations · Module 10", practice="Lab 6 · Load Balancing / Auto Scaling", local="Local 05 starts · C5R1 Part 1 / C5R2 Part 2", due="Local 05 due Mon 18 Jan, 23:59", concept=(
        ("Traffic", "A public endpoint accepts requests that drive application work."),
        ("Scale", "Unrestricted expensive requests can keep adding capacity up to the configured limit."),
        ("Control", "Limit abusive demand, then verify ordinary requests still succeed.")),
        check="What evidence shows the fix limits load without breaking legitimate use?", before="Open Module 10 and the scaling lab.", during="Do the AWS lab. Then start Local 05.", after="Finish your assigned Local 05 Part at home by Mon 18 Jan, 23:59. Keep request and response evidence."),
    dict(n=10, title="Foundations completion", aws="Cloud Foundations · Course Assessment", practice="Review weak topics, then take the Course Assessment", local="Finish Local 05 · C5R1 Part 1 / C5R2 Part 2", due="No class this week · Local 05 and Course Assessment due 18 Jan", concept=(
        ("Review", "Use the AWS modules and graded-lab feedback to find weak topics."),
        ("Assessment", "Complete the Course Assessment in AWS Academy under its LMS rules."),
        ("Record", "Keep the LMS result and submit Local 05 only in Classroom.")),
        check="Which work belongs in AWS Academy, and which belongs in Classroom?", before="Check your progress in AWS Academy: 10 Knowledge Checks and 6 graded labs.", during="Review weak topics, take the Course Assessment, then finish Local 05.", after="Turn in Local 05 by Mon 18 Jan, 23:59. Bring your questions to class on 19 Jan.",
        practice_label="At home", flow_section="HOMEWORK", flow_labels=("First", "Then", "Last")),
    dict(n=11, title="Security principles and IAM", aws="Cloud Security Foundations · Modules 1–2", practice="Policy and role reasoning", local="Local 06 preview · C5R1 Part 2 / C5R2 Part 1", due="Nothing to submit this week · Local 06 due 1 Feb", concept=(
        ("Principal", "Identify who makes the request and which role session they use."),
        ("Action", "Name the requested operation and resource precisely."),
        ("Decision", "Evaluate applicable Allow and Deny statements in context.")),
        check="What changes when the request runs under an assumed role?", before="Open CSF Modules 1–2; bring one access-control question.", during="Trace an IAM request with the instructor's Module 3 introduction.", after="Keep your policy trace. C5R1: test Docker at home before Week 12."),
    dict(n=12, title="Effective permissions", aws="Cloud Security Foundations · Module 3", practice="Lab 3.1 · S3 resource policies (60 min)", local="Local 06 · C5R1 Part 2 / C5R2 Part 1", due="Local 06 due Mon 1 Feb, 23:59", concept=(
        ("Identity", "The policy on a user or a role says what it may do."),
        ("Role", "First you take the role. After that, your requests come from the role."),
        ("Resource", "The policy on a bucket can also say Allow. If any policy says Deny, the answer is no.")),
        check="If the policy on your role says nothing about a bucket, can the bucket policy still say yes?", before="Open Module 3 and the Week 02 lab-entry guide. C5R1: start the Local 06 apps once at home.", during="Do Lab 3.1. For each try, note who asked and which policy decided.", after="Finish your Part of Local 06 and turn in the answer sheet."),
    dict(n=13, title="VPC security controls", aws="Cloud Security Foundations · Module 4", practice="Lab 4.1 · security groups (90 min)", local="Local 07 starts in Week 14 · C5R1 Part 2 / C5R2 Part 1", due="Nothing to submit in Classroom this week · Local 07 due Mon 15 Feb, 23:59", concept=(
        ("Security group", "A list of Allow rules on a server. It says who may connect, and on which port."),
        ("Network ACL", "A numbered list of rules on a subnet. It covers every server in that subnet."),
        ("Way in for admins", "The internet cannot connect straight to a private subnet. The lab shows two ways in.")),
        check="You cannot open the web page on a server. Which two lists of rules do you check?", before="Open Module 4. Sign in to AWS Academy and check that Lab 4.1 opens.", during="Do Lab 4.1. For each test, note from where, to where, and what happened.", after="Keep your notes for Local 07. C5R1: test Docker at home before Week 14."),
    dict(n=14, title="NACL: the first match decides", aws="Module 4 recap · no AWS lab this week", practice="Workshop · which rule decides?", local="Local 07 · C5R1 Part 2 / C5R2 Part 1", due="Local 07 due Mon 15 Feb, 23:59", concept=(
        ("Order", "Start at the lowest rule number and go up."),
        ("Match", "The first rule that matches decides: allow or deny. Then stop."),
        ("Check", "Test one source that must be blocked and one that must get in.")),
        check="For every request, ask: which rule matches first?", before="Bring your Week 03 VPC diagram and Week 13 notes. C5R1: start the Local 07 apps once at home.", during="Trace rules together. Then start your Part of Local 07.", after="Finish your Part of Local 07 and turn in the answer sheet."),
    dict(n=15, title="KMS and data protection", aws="Cloud Security Foundations · Module 5", practice="Lab 5.1 · AWS KMS (75 min in class)", local="Local 08: homework from Tue 16 Feb · C5R1 Part 2 / C5R2 Part 1", due="Local 07 due Mon 15 Feb, 23:59 · Local 08 due Mon 1 Mar, 23:59", concept=(
        ("Key", "Make a key in AWS KMS. Choose who may manage it and who may use it."),
        ("Data", "Use the key for a file in S3 and for the disk of a server."),
        ("Record", "Find who used the key in CloudTrail. Then turn the key off and see what changes.")),
        check="One file, two links: what happens when you open each one?", before="Open Module 5. Sign in to AWS Academy and check that Lab 5.1 opens.", during="Start Lab 5.1 as soon as you sit down. Write three short notes for each task.", after="Keep your notes for Local 08. Finish Lab 5.1 at home before you do Local 08. Homework starts on Tue 16 Feb: see page 7.",
        flow_band="No class meeting for Weeks 16 and 17 · Next and last teaching class: Tue 23 Feb"),
    dict(n=16, title="Two kinds of keys: follow them", aws="Module 5 recap · no AWS lab for Week 16", practice="Self-study · follow the keys with four paper cards", local="Local 08 · C5R1 Part 2 / C5R2 Part 1", due="No class meeting for Week 16 · Local 08 due Mon 1 Mar, 23:59", concept=(
        ("Lock", "A data key (the working key) locks the file."),
        ("Protect", "The KMS key (the main key) locks the data key. The KMS key stays inside AWS KMS."),
        ("Open later", "In our example, S3 asks KMS every time it opens the file.")),
        check="Follow the keys: where is each one after every step? The words are on page 4.", before="Open your Lab 5.1 notes and the Week 16 supplement slides. C5R1: check the last digit of your student ID.", during="Read pages 4–6. The card game on page 5 is practice: it is not graded. Then do your Part of Local 08.", after="Turn in Local 08 by Mon 1 Mar, 23:59. Week 17 homework runs at the same time.",
        practice_label="At home", flow_section="HOMEWORK", flow_labels=("First", "Then", "Last"),
        flow_band="Read this deck first. The supplement is harder to read. Use its slides 3 and 4 to check your cards.",
        subtitle="AWS Academy is the main lesson. This short deck connects it to your homework.", flow_title="What to do at home"),
    dict(n=17, title="Watch, count and alert", aws="Cloud Security Foundations · Module 6", practice="Lab 6.1 · CloudTrail and CloudWatch (about 75 min)", local="Local 09 · C5R1 Part 2 / C5R2 Part 1", due="No class meeting · homework from Tue 16 Feb · Local 09 due Mon 8 Mar, 23:59", concept=(
        ("Record", "CloudTrail writes down who did what, and when."),
        ("Match", "A rule or a filter looks for one kind of event."),
        ("Tell", "Amazon SNS sends an email, so a person can check what happened.")),
        check="If CloudTrail only writes records, who tells you that something happened?", before="Read Module 6. Open Lab 6.1 and check that you can read your email.", during="Do Lab 6.1 step by step. Do each test and look for the alert. Try to finish before the class on Tue 23 Feb.", after="Read the Local 09 README. Do your Part and turn in by Mon 8 Mar. No late work.",
        practice_label="At home", flow_section="HOMEWORK", flow_labels=("First", "Then", "Last"),
        subtitle="AWS Academy is the main lesson. This short deck connects it to your homework.", flow_title="What to do at home"),
    dict(n=18, title="Check, fix, check again", aws="Cloud Security Foundations · Module 7", practice="Lab 7.1 · AWS Config and Lambda", local="Local 10 · C5R1 Part 2 / C5R2 Part 1", due="Last teaching class · Mock exam on Tue 2 Mar · Local 10 due Mon 8 Mar, 23:59", concept=(
        ("Check", "AWS Config looks at a setting and compares it with a rule."),
        ("Fix", "A Lambda function can change the setting. Something must call the function."),
        ("Check again", "A person opens the setting again and reads it.")),
        check="In Lab 7.1, what calls the Lambda function? Find that step in the lab.", before="Try to finish Module 6 and Lab 6.1 before this class. Read Module 7. C5R1: start Docker before class.", during="Do Lab 7.1. Write down the inbound rules three times: at the start, after your change, and at the end.", after="Do your Part of Local 10. Local 08: due Mon 1 Mar. Local 09 and Local 10: due Mon 8 Mar, no late work."),
]

# Worksheet-specific topics that need explicit teaching before the local
# assessment. Keep these in the teaching week.
SUPPLEMENTS = {
    4: ("Instance role and unsafe fetch", (
        ("Metadata", "On the instance", "The EC2 metadata endpoint is reachable from the instance; an outside caller cannot fetch it directly."),
        ("SSRF", "Borrowed access", "An attacker-controlled URL makes the app fetch an internal target using the instance's network access."),
        ("Fix", "Check destinations", "Allow intended hosts; validate resolved addresses and redirects before each request. Keep the role least-privileged.")),
        "Local 02: a login check alone does not make an unsafe URL safe."),
    9: ("Scaling and the local abuse case", (
        ("Traffic path", "LB → target group → ASG", "The load balancer routes to healthy targets; the Auto Scaling Group adds or removes instances within its limits."),
        ("Cost bound", "Minimum and maximum", "Minimum preserves baseline capacity; maximum limits scale and cost, but a high maximum still permits costly abuse."),
        ("Two controls", "Key + rate limit", "An API key identifies an allowed caller; a rate limit bounds calls even if a valid key is leaked.")),
        "Local 05: check that normal requests still succeed after both controls are applied."),
    12: ("Who can a bucket policy let in?", (
        ("Wildcard", "Principal: *", "Everyone matches this, even a caller with no AWS account. Read the rest of the statement next."),
        ("Condition", "One more test", "The Allow works only if the condition also matches. Ask: who can pass this test?"),
        ("Safety switch", "Block Public Access", "S3 can block public access even when a bucket policy says Allow.")),
        "Read the whole statement: Principal, Action, Resource and Condition."),
}


# Plain-language add-on for Week 03 (original wording; no AWS Academy material).
# Teacher notes hold the answers. NACL and NAT stay for Weeks 13-14 and Local 07.
WEEK3_PLAIN = (
    ('PLAIN WORDS', 'What is a VPC?', (
        ('Think of', 'VPC = a fenced compound', 'Your own logically separate network in AWS. Access rules decide who can reach what.'),
        ('Inside it', 'Subnet = a section', 'A VPC is split into subnets. Each subnet sits in one Availability Zone.'),
        ('In the subnet', 'Instance = a server', 'Your EC2 server sits in one subnet, like a person in one room.')),
     'A new custom VPC has no internet connection until you add one.',
     "TEACHER NOTE (plain-language add-on for Week 03). Use the compound analogy: the fence is the VPC, the sections are subnets, the person in a room is the EC2 instance. Be precise on three points. (1) A VPC is logically isolated, not magically private: who can reach what depends on routes and security rules. (2) A newly created custom VPC has no internet connection until an internet gateway and routes are added; the default VPC already has internet connectivity configured; traffic inside the VPC still depends on routing and security rules. (3) Say 'section' or 'subnet', not 'zone': a subnet lives in one Availability Zone, and 'zone' already means something in AWS. Do not copy AWS Academy slides; this is our own wording. Ask: where would you put a database, and where a website?"),
    ('PUBLIC OR PRIVATE', 'What makes a subnet public?', (
        ('Public subnet', 'Has a route to the internet', 'Its route table sends internet traffic to an internet gateway.'),
        ('Private subnet', 'No direct route to the internet', 'Used for things like a database. Access comes only through paths you set up.'),
        ('Security group', 'A firewall on the server', 'It lists the traffic allowed in and out. Replies to allowed traffic are let through.')),
     'Can a public subnet alone make an instance reachable?',
     "TEACHER NOTE. Answer to the question on the band: NO. A public subnet is not enough. This is a simplified checklist for a server reached directly from the internet, and it assumes an internet gateway is attached to the VPC, the network ACLs allow the traffic, and an application is listening: (1) the subnet's route table sends internet traffic to the internet gateway (that route is what makes a subnet public), (2) the instance has a public address, and (3) its security group allows that port. Three short cases to try: a subnet with no route to the gateway is not a public subnet; no public address; port not allowed. A private subnet has no direct route to the internet gateway, but outsiders can still reach things in it through paths someone configures, such as a load balancer or a VPN. Keep NACLs and NAT for Week 13-14 and Local 07."),
    ('DRAW YOUR PATH', 'Draw one traffic path', (
        ('Step 1', 'Draw the subnet and server', 'Draw the VPC, a subnet inside it, and the web server inside the subnet.'),
        ('Step 2', 'Add the path and the checks', "Draw the internet gateway at the VPC edge. Mark the subnet's route and the server's security group."),
        ('Step 3', 'Find the missing piece', 'Remove one piece. Say what breaks. That is the skill you will reuse.')),
     'Keep your drawing. Local 07 (Week 14) builds on it with network ACLs and NAT.',
     "TEACHER NOTE. This is the in-class drawing task, with an example format so students know what to draw. Model drawing: a box for the VPC; inside it a public subnet box; inside that the web server with its security group attached (allowing 443); the subnet's route table with 0.0.0.0/0 pointing to the internet gateway; the internet gateway drawn on the VPC edge; an arrow from the Internet through the gateway to the server. The route table and security group are settings that the traffic is checked against, not boxes the traffic travels through. Accept a hand drawing or a photo. Local 07 does not ask for a diagram, so say only that the drawing helps them think about Weeks 13-14, not that it is required."),
)


# Plain-language add-on for Week 04 (original wording; no AWS Academy material).
# Teacher notes hold the answers and link to Local 02 Part 1 Q1, Q2, Q4, Q5 and Q6.
WEEK4_PLAIN = (
    ('PLAIN WORDS', 'What does an instance role do?', (
        ('Think of', 'Role = what it may do', 'A role is a set of permissions. AWS gives the server temporary credentials (a badge) to use it.'),
        ('Where from', 'IMDS = the badge desk', 'The instance metadata service (IMDS) hands the server its badge. Internet users cannot reach it directly.'),
        ('Why it is good', 'No key in the code', 'No long-lived key sits in GitHub. But a badge can still be stolen, so protect it.')),
     'Safer than an access key in the code, but the temporary badge must still be protected.',
     'TEACHER NOTE (plain-language add-on for Week 04, links to Local 02 Part 1 Q1, Q2 and Q5). Keep three ideas apart: the role is the set of permissions; the temporary credentials are the badge the server uses; the instance metadata service (IMDS, at 169.254.169.254) is the instance-local service that supplies metadata and, when a role is attached, its temporary credentials. Internet clients cannot reach that address directly, but vulnerable software running on the instance can relay a request to it. Temporary credentials still must be protected: a stolen badge works until it expires, so give the role only the permissions it needs (least privilege) to limit the damage. Own wording; no AWS Academy slides copied.'),
    ('PLAIN WORDS', 'What is SSRF?', (
        ('A normal feature', 'Preview this link', 'You type a URL. The server downloads that page and shows it to you.'),
        ('The trick', 'Ask for its own desk', 'In our lab the attacker types the metadata address and the weak app fetches its own badge.'),
        ('The name', 'SSRF', 'Server-Side Request Forgery: the server is tricked into making a request for the attacker.')),
     'The attacker never touches the badge desk. The trusted server does it for them.',
     "TEACHER NOTE. SSRF = Server-Side Request Forgery. Walk through the local lab in words only: the vulnerable app's /fetch-preview does a plain requests.get(url) on whatever URL it is given, so a URL that points at the app's own metadata route returns the fake credentials. Say clearly that this is a local simulation of an IMDSv1-style attack. In real AWS, IMDSv2 asks for a session token first, so a simple relayed GET does not return credentials; requiring IMDSv2 is one real control, and the app should still be fixed. Do not ask students to probe real metadata endpoints or other systems; use only the supplied local scenario."),
    ('CHECK THE FIX', 'How do we check the fix?', (
        ('Check 1', 'A normal request', 'Name one request that should still work after the fix. What should happen?'),
        ('Check 2', 'An attack request', 'Name one request that should be refused after the fix. What should happen?'),
        ('Why both', 'Why do we need both?', 'What does each check prove? Answer in your own words.')),
     'Use only the supplied local scenario. Never probe real metadata endpoints or other systems.',
     'TEACHER NOTE. The slide poses the questions only; the model answers are in this note and not on the slide, so Local 02 Part 1 Q6 stays an assessed answer. These are the two checks Q6 asks for. In the local lab the fixed app (:8117) returns 403 {"error":"blocked","reason":"internal/metadata URL not allowed"} for both the localhost form and the 169.254.169.254 form, and 200 \'fetched\' for an ordinary URL; it also rejects a redirect that points at an internal target. The fixed app blocks internal targets (loopback, link-local, the metadata path, redirects); it is not a strict allowlist, so say \'block internal destinations\', and mention that an allowlist of intended hosts is the stronger design. For Q4 (\'name two ways to stop the attack\'), accept two preventive controls such as: validate the destination and any redirects before fetching (block loopback, link-local and metadata addresses, or use an allowlist); require IMDSv2 or otherwise limit access to the metadata service. Least privilege (giving the role only the permissions it needs) limits the damage if credentials are stolen but does not stop the attack, so credit it under Q5, not as a preventive control for Q4.'),
)


# Plain-language add-on for Week 05 (original wording; no AWS Academy material).
# Slide 3 poses the Local 03 Q5 questions only; the answers stay in the teacher notes.
WEEK5_PLAIN = (
    ('PLAIN WORDS', 'What does Lambda do?', (
        ('Think of', 'Lambda = a helper on call', 'A small piece of code that runs only when something happens. No server to keep on.'),
        ('What wakes it', 'An event', 'A file is uploaded, a timer ticks, or a message arrives. Then your code runs.'),
        ('The cost idea', 'Requests and run time', 'Normal on-demand Lambda is charged per request and run time, not for waiting.')),
     'Lambda is code that waits for an event, runs, then stops.',
     'TEACHER NOTE (plain-language add-on for Week 05, links to Local 03 Part 1 Q5). Helper-on-call analogy: the helper is called when there is a job. Keep it to the idea of an event-driven function. On cost, be accurate: ordinary on-demand Lambda is charged mainly by the number of requests and the run time, so a function that is not running costs nothing; optional settings such as Provisioned Concurrency keep capacity ready and can add charges while the function is idle. The AWS Academy Lambda activity is the hands-on part; this slide only supplies the plain words. Own wording; no AWS Academy slides copied.'),
    ('PLAIN WORDS', 'What is SNS?', (
        ('Think of', 'Topic = a notice board', 'Lambda posts a message to the topic. SNS then tries to deliver it to the subscribers.'),
        ('Who gets it', 'Subscription = a name on the list', 'An email address that asked for the notices. It must confirm by clicking a link first.'),
        ('The action', 'Publish = pinning a notice', 'A successful Publish means SNS accepted the message. It does not prove the email arrived.')),
     'Topic, subscription and publish are three different things.',
     'TEACHER NOTE. In the Local 03 scenario a Lambda function publishes a message to an SNS Standard topic that has an email subscription. Roles: Lambda publishes; the topic receives the message; SNS attempts delivery to each confirmed subscription. Be accurate about delivery: it can fail, and Standard topics can deliver a message more than once. Why confirm: it shows the owner of the address wants the emails, so nobody can sign someone else up and spam them. A successful Publish response only shows SNS accepted the message; delivery to a mailbox can still fail or land in spam.'),
    ('CHECK YOURSELF', 'Three questions for Local 03 Q5', (
        ('Question 1', 'Who does what?', 'Say in one line what Lambda, the topic and the subscription each do.'),
        ('Question 2', 'Why confirm?', 'Why must an email subscription be confirmed? Does a successful Publish prove the email arrived?'),
        ('Question 3', 'A late subscriber?', 'Someone subscribes after a message was sent. Will they get it? Say why.')),
     'Answer in your own words. The answers are not on this slide.',
     'TEACHER NOTE. The slide poses the questions only; the model answers are below and are not on the slide, so Q5 stays an assessed answer. These are the parts Local 03 Part 1 Q5 asks for (model answers: Lambda publishes, the topic receives, SNS attempts delivery to each confirmed subscription; confirmation shows the address owner wants the emails; a successful Publish proves only that SNS accepted the message; a Standard topic does not replay old messages): the roles of Lambda, the topic and the subscription; why the email subscription must be confirmed; whether a successful Publish proves the email reached the recipient (no); and why a subscriber added later should not expect past messages (a Standard topic does not replay). Accept answers in Thai or English; mark the reasoning, not the length. Keep AWS names in English.'),
)


# Plain-language add-on for Week 06 (original wording; no AWS Academy material).
# Slide 3 poses the Local 03 Q1-Q3 questions only; the answers stay in the teacher notes.
WEEK6_PLAIN = (
    ('PLAIN WORDS', 'EBS or S3?', (
        ('Think of', 'EBS = a disk for a server', 'A volume usually attached to one EC2 server. The server uses it like a normal disk.'),
        ('Think of', 'S3 = a filing cabinet', 'Files (objects) kept in a bucket. Others can reach them over the internet if the rules allow.'),
        ('Why it matters', 'Both need access rules', 'A disk is used through its server. A bucket is reached by requests, so its rules matter.')),
     'The AWS lab covers EBS. The local lab is about the rules on an S3 bucket.',
     'TEACHER NOTE (plain-language add-on for Week 06, links to Local 03 Part 1 Q1 to Q3 and Part 2). EBS = block storage that behaves like a disk for an EC2 instance (in the lab the volume and the instance must be in the same Availability Zone). A volume is a separate resource: it can be detached and reattached, and it needs access controls too. S3 = object storage: files kept in a bucket and reached by name through service requests. The point for Local 03 is that a bucket can be shared, so the access rules matter. Bucket policies are one part of how S3 decides: IAM policies, explicit denies and S3 Block Public Access can also change the result. Own wording; no AWS Academy slides copied.'),
    ('PLAIN WORDS', 'Who is allowed into the bucket?', (
        ('Bucket policy', 'Rules on the cabinet door', 'A bucket policy says allow or deny: who, which action, on which objects, under what conditions.'),
        ('Principal', 'A star means everyone', 'Principal: * matches every caller, including people who are not logged in.'),
        ('Action', 'Read or write?', 'GetObject reads an object. PutObject uploads one; the same name replaces it (unless versioning is on).')),
     'Read a rule in parts: who, which action, which objects, any conditions.',
     "TEACHER NOTE. Principal is the 'who'; a star matches every caller, including anonymous callers with no credentials, but a match alone grants nothing: the Effect (Allow or Deny), the Resource, any Conditions and other controls also matter. Action is the 'what': s3:GetObject reads an object, s3:PutObject writes one under a key and replaces the current content if the key already exists (with versioning on, the older version can be kept). For object actions the Resource is the objects, for example arn:aws:s3:::bucket-name/*, not just the bucket. The local lab (:8105 vulnerable, :8106 fixed) shows the same bucket answering an anonymous PUT with 200 on the vulnerable app and 403 AccessDenied on the fixed one, while an anonymous GET works on both. Do not tell students the answers to Q1 to Q3 here; use this slide only to explain the words."),
    ('CHECK YOURSELF', 'Three questions for Local 03', (
        ('Question 1', 'Public read', 'In this lab a website bucket lets everyone read. Is that a mistake? Say why or why not.'),
        ('Question 2', 'Public write', 'If everyone could also write, what could an attacker do that read-only does not allow?'),
        ('Question 3', 'Least privilege', 'In this lab the bucket must be public to read. What does least privilege mean for its policy?')),
     'Answer in your own words. The answers are not on this slide.',
     'TEACHER NOTE. The slide poses the questions only; the model answers are in this note, not on the slide, so Local 03 Part 1 Q1 to Q3 stay assessed answers. Model answers: Q1 in this lab the website is served directly from S3, so public read is correct because browsers fetch pages anonymously; the mistake would be extra permissions, not read access (a real site can also serve a private bucket through a CDN such as CloudFront, but that is not this lab). Q2 with PutObject open to everyone an attacker can overwrite files such as index.html, which is website defacement, and can plant content that visitors trust. Q3 least privilege does not mean no public access; it means choosing exactly which actions are public, so GetObject only for the objects the site needs, and keeping write for a named role. Accept answers in Thai or English; mark the reasoning, not the length. Q4 asks for a real or plausible consequence; Q5 (Lambda and SNS) was taught in Week 05.'),
)


# Plain-language add-on for Week 07 (original wording; no AWS Academy material).
# Slide 3 poses the Local 04 Q1, Q2 and Q4 questions only; the answers stay in the teacher notes.
WEEK7_PLAIN = (
    ('PLAIN WORDS', 'What does RDS do for you?', (
        ('AWS looks after', 'Most routine server work', 'Hardware, the operating system and the database software are mostly run by AWS.'),
        ('You look after', 'Your data and who can reach it', 'Your tables and data, user permissions, and the network rules such as the security group.'),
        ('Why it matters', 'Managed is not magic', 'AWS cannot know who should reach your database. You must restrict access to the people and apps that need it.')),
     'In Lab 5, say which tasks AWS already did and which ones are yours.',
     'TEACHER NOTE (plain-language add-on for Week 07, supports the AWS Lab 5 RDS discussion and the shared responsibility idea from Week 01-02). Amazon RDS is a managed relational database service. AWS does most of the routine work for the underlying server: hardware, the operating system and installing and patching the database engine (patching follows maintenance windows and settings). The customer still designs the data, controls who can connect and what they can do, and sets the network rules (for example whether the database is reachable from the internet), and chooses backup and recovery settings. Do not claim that backups or security are automatic in every case: they depend on the settings. Public reachability is not by itself a mistake (RDS can serve trusted clients over the internet); the point is that the customer decides and restricts who may connect. Own wording; no AWS Academy slides copied.'),
    ('PLAIN WORDS', 'S3 versioning in plain words', (
        ('Think of', 'Versioning = a history', 'With versioning on, S3 keeps each version of an object as a full copy, not just the latest.'),
        ('Same name', 'A new upload adds a version', 'Uploading under an existing key makes a new current version. Older versions stay as noncurrent versions.'),
        ('A delete', 'A plain delete adds a marker', 'A plain delete hides the object behind a delete marker. The stored versions are not erased.')),
     "Key = the object's name. Version ID = S3's label for one version; it does not show the order.",
     "TEACHER NOTE. Words to teach: bucket, object, key (the object's name), version ID (an opaque identifier for one version, not a sequence number), current version, noncurrent version, delete marker. With versioning on, S3 stores each version as a complete object (no differences are stored). A PUT to an existing key creates a new current version and the previous one becomes noncurrent. A DELETE without a version ID adds a delete marker as the current version, so an ordinary request behaves as if the object were deleted; the older versions are kept and can still be retrieved by version ID. Do not tell students here how to recover an overwritten object or what suspending does: those are Local 04 Q1 and Q4."),
    ('CHECK YOURSELF', 'Three questions for Local 04', (
        ('Question 1', 'An overwrite', 'Versioning is on and someone overwrites a file. What happens to the old data? How do you get it back?'),
        ('Question 2', 'A 30-day rule', 'A lifecycle rule changes the storage class after 30 days. What happens to current and noncurrent versions?'),
        ('Question 4', 'Turning it off', 'Can the bucket go back to unversioned? What can you change it to, and what happens to the versions?')),
     'Your own words, no answers here. Question 3 (replication) comes in Week 08.',
     "TEACHER NOTE. The slide poses the questions only; the model answers are in this note, not on the slide, so Local 04 Part 1 Q1, Q2 and Q4 stay assessed answers (the worksheet's Q3, replication, is taught in Week 08; Q4 is labelled Question 4 on the slide to match the worksheet). Model answers: Q1 the old data is still there as a noncurrent version; it can be retrieved by its version ID, for example by copying that version to the same key so it becomes the current version, or by permanently deleting the mistaken current version by its version ID (an ordinary delete only adds a delete marker); without versioning the overwrite replaces the old data and it is lost. Q2 a lifecycle rule has separate actions: one transitions current versions and a different action transitions noncurrent versions, so it is two actions; a rule that names only one of them leaves the other versions where they are. The two clocks differ: a current version's age is counted from when it was created, a noncurrent version's age from when it became noncurrent. The question describes the rule only loosely, so also accept an answer that says the result depends on which actions the rule actually has. Q4 once versioning has been enabled the bucket cannot go back to unversioned; the only other state is suspended, which stops S3 keeping a separate version for every upload: new uploads use a null version ID and can overwrite that null version, while existing non-null versions remain (and keep their storage cost), so it is not a real undo. Accept answers in Thai or English; mark the reasoning, not the length."),
)


# Plain-language add-on for Week 08 (original wording; no AWS Academy material).
# Slide 3 poses the Local 04 Q3 question, a review pointer and a method card; the answers stay in the teacher notes.
WEEK8_PLAIN = (
    ('PLAIN WORDS', 'Replication in plain words', (
        ('Think of', 'Replication = a second copy', 'S3 can copy objects from one bucket to another, for example in another Region. The copy is a separate object.'),
        ('New writes', 'The rule watches new objects', 'Once a replication rule is active, S3 copies new objects and new versions that match the rule. It does not copy what was already there.'),
        ('Old data', 'Old objects need a separate step', 'S3 Batch Replication is a separate job. Run it to copy objects that existed before the rule. Check its report to see what worked.')),
     'The rule covers new writes. Old objects need a Batch Replication job.',
     "TEACHER NOTE (plain-language add-on for Week 08, supports S3 supplement slide 4 and Local 04). Say 'live replication' for the ongoing rule: it applies to new objects and new versions created after the replication configuration is added and that match the rule. Objects that already existed are not copied by the rule; S3 Batch Replication is the separate job for them (it can also be used to retry failed copies; the job report shows what succeeded). It is not automatic or guaranteed. The worksheet says 'cross-region replication (CRR)' for the same idea; if a student's AWS page uses other words, mark the substance. Replication in the usual setup also needs versioning on both buckets; do not go further than the lab README references. Own wording; no AWS Academy slides copied."),
    ('PLAIN WORDS', 'A copy is not instant', (
        ('Timing', 'Replication takes time', 'S3 copies objects in the background. A successful upload to the source does not mean the copy is already at the destination.'),
        ('Status', 'Check the status', 'On the original object in the source bucket: PENDING = still waiting, COMPLETED = copied, FAILED = not copied.'),
        ('Why it varies', 'It depends', 'Copy time can depend on which two Regions you use and on how large the object is. Large objects can take longer.')),
     'Ask two things: is the object covered, and has its copy arrived?',
     "TEACHER NOTE. This slide teaches replication timing, which the S3 supplement slide 4 does not: replication is asynchronous, so a successful source upload does not prove the replica exists at that instant (the object can still be PENDING, and replication can fail). The status values on the original object in the source bucket are PENDING, COMPLETED and FAILED; the copy at the destination normally shows REPLICA (S3 documentation: Getting replication status information; Troubleshooting replication). Most replicas arrive within minutes, but timing can depend on the Region pair and the object size, and large objects can take hours. Do not say that a longer distance is always slower. This is the idea behind one of the four Part 2a passages, so teach the general point only; do not read the worksheet passages aloud and do not say which variant it belongs to. Keep Part 2b and the viva on pre-existing objects (coverage), which is slide 1 of this add-on."),
    ('CHECK YOURSELF', 'Questions for Local 04', (
        ('Question 3', 'Replication and data', 'Your bucket has two years of objects. You turn on replication. Is it all in the other Region tomorrow? What would you do?'),
        ('Review', 'Questions 1, 2 and 4', 'Versioning, lifecycle rules and turning versioning off. Read your Week 07 answers again.'),
        ('Everyone', 'Check a claim', 'A confident text about AWS can still be wrong. Find the sentence on the AWS page that proves or disproves it.')),
     'Your own words, no answers here. Work on your assigned Part only.',
     "TEACHER NOTE. The slide poses the question and a method only; model answers are in this note, not on the slide, so Local 04 Part 1 Q3 stays an assessed answer. Model answer Q3: no. By default live replication only copies objects created or modified after the replication configuration is added; it does not copy the two years of existing objects, however long they wait. To get the old objects into the destination, run a separate one-time S3 Batch Replication job. Accept answers in Thai or English; mark the reasoning, not the length. Part 2b (AIR-Sec) asks the same idea in plain English for a parent; Part 2c is the viva. The 'Check a claim' card is the method for Part 2a: students check their own variant against the AWS references in the lab README, and must not describe another student's variant."),
)


# Plain-language add-on for Week 09 (original wording; no AWS Academy material).
# Local 05 questions are posed only; model answers stay in the git-ignored key.
WEEK9_PLAIN = (
    ('PLAIN WORDS', 'Three parts that work together', (
        ('Think of', 'Load balancer = the greeter', 'A greeter at a busy canteen sends each customer to an open counter. A load balancer sends each request to a server.'),
        ('The list', 'Target group = the counters', 'This is the list of servers. The load balancer tests each one and normally sends requests only to healthy servers.'),
        ('The manager', 'Auto Scaling group = staffing', 'The manager opens or closes counters. An Auto Scaling group adds or removes servers when demand changes.')),
     'Request → load balancer → a healthy server in the target group',
     "TEACHER NOTE (plain-language add-on for Week 09, supports AWS Lab 6 and Local 05). Walk through the canteen once: customer = request, greeter = load balancer, list of counters = target group, counter = EC2 instance, manager = Auto Scaling group. In Lab 6 ask students to point at each part on their own console. Be precise: the target group is a list plus health check settings, and it can hold unhealthy servers. The load balancer runs the checks and normally routes only to healthy targets. Local 05 Part 1 Q1 also asks what is lost with no target group: do not answer that here, only ask it. Own wording; no AWS Academy slides copied."),
    ('PLAIN WORDS', 'How the group changes size', (
        ('Three numbers', 'Minimum, desired, maximum', 'Desired is how many servers the group tries to run now. It must stay between the minimum and the maximum.'),
        ('A signal', 'An alarm starts a rule', 'You set a goal, such as how busy the servers are on average. An alarm can start the rule that changes the group size.'),
        ('Not instant', 'Give it a few minutes', 'A new server needs time to start and pass a test before it gets requests. When it is quiet, the group can remove servers.')),
     'In Lab 6, find the three numbers first. Then watch the server count change.',
     "TEACHER NOTE. Use this slide just before Task 5 of Lab 6, when students wait for the alarms. In Lab 6 the alarm triggers a scaling policy, and the policy changes the desired capacity. A new instance then needs time to launch and pass the load balancer's health check. Say aloud that Local 05 is a simulation: it is a counter in a small Flask app, it scales instantly, it only counts up, and it has no real load balancer. Local 05 Part 1 Q2 and Q3 ask what the minimum and maximum are for and what goes wrong with a very high maximum. This slide only says what the numbers are; let students write the reasons and the examples."),
    ('CHECK YOURSELF', 'Questions for Local 05', (
        ('C5R1 · Part 1', 'What would you lose?', 'Imagine a load balancer with a fixed list of servers and no target group. What becomes harder? Write it in your own words.'),
        ('C5R2 · Part 2', 'What did the caller take?', 'Look at the app that asks for no key. It accepts every request and does not crash. So what did the caller use up?'),
        ('Everyone', 'Check a claim', 'Someone says: "It scaled, so it worked." Is that always good news? Find evidence in your lab before you answer.')),
     'Your own words, no answers here. Work on your assigned Part only.',
     "TEACHER NOTE. The slide poses questions only. Model answers are in the instructor key (git-ignored), not here, because this deck is public. C5R1 does Part 1 (Conventional) and C5R2 does Part 2 (AIR-Sec); rooms swap at Local 06. Do not say how many keyed calls the fixed app accepts: Part 2c asks students to read that from their own terminal. Remind everyone: the request loop is only for the lab on your own computer, never a real site (ETHICS.md rules 1-2). Local 05 is due Mon 18 Jan 2027, 23:59; there is no Week 10 class, so 2b, 2c and any unfinished Part 1 answers are homework."),
)


# Week 11: plain-language slides for the guided policy trace (not from an AWS file).
WEEK11_PLAIN = (
    ('IN PLAIN WORDS', 'Three policies, three questions', (
        ('On a user or role', 'Identity policy', 'It is attached to a user or a role. It says what that user or role may do.'),
        ('Only on a role', 'Trust policy', 'It says who may take this role. It does not say which files the role may open.'),
        ('On a resource', 'Resource policy', 'It is attached to a resource, such as a bucket. It names who may use it, and how.')),
     'A role has two: a trust policy (who may take it) and an identity policy (what it may do).',
     "TEACHER NOTE. Use this in the 25-minute users, roles and trust slot, with the attached Module 3 slides. A trust policy is technically a resource-based policy attached to a role; keep that for a student who asks."),
    ('IN PLAIN WORDS', 'After taking a role, who is asking?', (
        ('Before', 'You are the user', 'Your requests use the permissions of your own user.'),
        ('Take the role', 'AWS checks first', 'The trust policy must allow it. Then you get temporary keys for the role.'),
        ('After', 'You act as the role', 'A request made with those keys comes from the role, not from your user. It still needs an Allow.')),
     'Taking a role is one request. Reading a file is another request. Check both.',
     "TEACHER NOTE. Stress the last card: a successful AssumeRole does not grant every S3 action. The role's permissions replace the user's for requests made with the role credentials; they are not added together. The user may also need an Allow for sts:AssumeRole; the practice sheet gives one."),
    ('IN PLAIN WORDS', 'Three steps to yes or no', (
        ('Step 1', 'Write the request', 'Who asks? Which action? On which resource? With the keys of a role, who = the role.'),
        ('Step 2', 'Look for a Deny', 'Does a Deny match this request? Then stop. The answer is no, even if an Allow also matches.'),
        ('Step 3', 'Look for an Allow', 'Does an Allow match? Then yes. If nothing says Allow, the answer is no.')),
     'This is the simple case: one AWS account. Other controls can still block a request.',
     "TEACHER NOTE. Leave this slide on the screen during the 45-minute trace. Same account: an Allow in either the identity policy or the bucket policy is enough. Across accounts both sides must allow. Permissions boundaries, SCPs, session policies and S3 Block Public Access are left out on purpose; name them only if asked."),
    ('PRACTICE', 'Trace it together: class-reports', (
        ('User', 'mali', 'May take the role ReportReader. No permission for any bucket.'),
        ('Role', 'ReportReader', 'Trust policy: mali may take it. Identity policy: may read files in class-reports.'),
        ('Bucket', 'class-reports', 'Its policy lets ReportReader add files. It denies deleting files to everyone.')),
     'Use the practice sheet. Write who, action, resource, then yes or no, and why.',
     "TEACHER NOTE. Answers are in the instructor class script, not here, because this deck is public. This is practice, not Local 06: names and policies are different on purpose."),
)


# Plain-language add-on for Week 12: running Lab 3.1 with a purpose, then reading
# the local lab's answers. No Local 06 answers: this deck is public.
WEEK12_PLAIN = (
    ('LAB 3.1', 'Three notes for every try', (
        ('Before', 'Who am I now?', 'Look at the top right of the AWS console. Are you the user, or the role?'),
        ('Try', 'One action, one bucket', 'Write the action and the bucket. Guess yes or no before you click.'),
        ('After', 'Which policy decided?', 'Look for a Deny and an Allow that match. Not sure? Write which policies you checked.')),
     'A failed try is a result too. Write it down; do not change a policy to make it pass.',
     "TEACHER NOTE. Show this before the 60-minute AWS lab and leave it on the screen. Follow the current LMS steps; this slide does not replace them. The notes are what C5R2 needs for Part 1 Q2. Do not give the Q2 answer: ask 'who is asking now?' and 'which policy says that?'."),
    ('LOCAL 06', 'AWS lab and local lab', (
        ('AWS Academy', 'Real IAM', 'AWS checks every policy that applies. Your lab result is saved in AWS Academy.'),
        ('Local lab', 'A small model', 'Two small apps run on your computer. One has a weak bucket policy; the other has a fixed one.'),
        ('Not in the model', 'No trust, no Deny', 'Anyone can ask the local app for a role token. Send no token, and you are anonymous.')),
     'Use Lab 3.1 to see what AWS does. Use the local lab to compare two policies.',
     "TEACHER NOTE. Both rooms. The model has no Deny, conditions or trust policy, and leaves out Block Public Access, permissions boundaries and accounts. Tokens live in memory: after a restart, take the role again. A token from port 8107 does not work on port 8108."),
    ('LOCAL 06', 'Read the answer from the app', (
        ('HTTP 200', 'Allowed', 'A policy allowed the request, and it worked.'),
        ('HTTP 403', 'Not allowed', 'No policy allowed the request. The app says AccessDenied.'),
        ('HTTP 404', 'Allowed, but no file', 'You may read here, but this file does not exist. The app says NoSuchKey.')),
     'This is our local app. Real S3 may answer 403 for a missing file if you may not list the bucket.',
     "TEACHER NOTE. C5R1 uses this while running the Step-by-step. Save the whole command and the whole answer, not only the number. C5R2 can use it to read the class demo."),
)

# Week 13 is almost all lab time, so these slides are for pacing and reading results.
# They leave the stateful/stateless and first-match reasoning to Local 07.
WEEK13_PLAIN = (
    ('LAB 4.1', 'Eight tasks in three parts', (
        ('Tasks 1–2', 'Look', 'Find the subnets, the route tables and the security groups. Do not change anything yet.'),
        ('Tasks 3–6', 'Limit web access', 'Open the web pages first. Then limit who can open them, one change at a time.'),
        ('Tasks 7–8', 'Reach the private server', 'Connect in two ways: through a bastion host, and with Session Manager.')),
     'Not finished when the class ends? Finish Lab 4.1 at home.',
     "TEACHER NOTE. Task names follow the lab page in the AWS Module 4 deck (8 tasks, 90 minutes). The LMS steps are the authority. Suggested pace from the start of class: tasks 1-2 done by 0:25, tasks 3-6 by 1:05, tasks 7-8 by 1:35."),
    ('LAB 4.1', 'Three notes for every test', (
        ('From', 'Who connects?', 'Your computer, or another server? Write the address or the server name.'),
        ('To', 'Which server and port?', 'Write the server name and the port. For http, the usual port is 80.'),
        ('Result', 'Open or blocked?', 'Write what you saw, and the rule you think decided.')),
     'After each change, test two things: one that must work and one that must be blocked.',
     "TEACHER NOTE. Leave this slide up during the lab. A blocked test alone does not show that the design is right: the wanted traffic must still pass. The notes help in Week 14; Local 07 does not ask students to hand them in."),
    ('LAB 4.1', 'The page does not open. Why?', (
        ('It keeps loading', 'Often a blocked path', 'A security group or network ACL drops the traffic and sends no answer. Check the rules and the route.'),
        ('Refused at once', 'Often no web server', 'Something said no at once. Check the port, and check that the web server is running.'),
        ('Wrong address', 'http or https?', 'The browser may change http to https. That is usually port 443, not 80. Use the exact address in the lab.')),
     'Read the result first. Then change one rule, not five.',
     "TEACHER NOTE. These are likely causes, not proof. A timeout can also come from a missing route, no public address or a stopped instance. In the lab, a page that stops loading can be the expected result of the task, so ask students what the task wanted before they change a rule."),
)

# Week 14: read a range, trace a new rule list, read the local app's answer.
# The practice rules differ from Local 07 on purpose, and this deck is public: no answers here.
WEEK14_PLAIN = (
    ('WORKSHOP', 'Is this address in the range?', (
        ('Everyone', '0.0.0.0/0', 'Every IPv4 address is in this range: the internet, and your own servers too.'),
        ('One subnet', '10.0.1.0/24', 'From 10.0.1.0 to 10.0.1.255. The first three numbers must be the same.'),
        ('One address', '203.0.113.55/32', 'Only this one address. Change any number and it does not match.')),
     'In our practice, a rule matches when the address is in the range and the port is the same.',
     "TEACHER NOTE. In these exercises a rule matches on source range and port. Real NACL rules also check the protocol and can use a port range. Ask: is 10.0.2.9 in 10.0.1.0/24? (No.) Is it in 0.0.0.0/0? (Yes.)"),
    ('PRACTICE', 'Which rule decides?', (
        ('Rule 50', 'DENY 198.51.100.0/24', 'Port 80. The team wants to block this network.'),
        ('Rule 60', 'ALLOW 0.0.0.0/0', 'Port 80. The team wants the public web page to open.'),
        ('Rule 70', 'DENY 192.0.2.0/24', 'Port 80. The team wants to block this network too. They added it last.')),
     'Trace port 80 from 198.51.100.7, 203.0.113.9 and 192.0.2.4. Which rule decides?',
     "TEACHER NOTE. Work alone 3 minutes, then compare in pairs. The answers are in the instructor class script, not here. This is practice, not Local 07: the port, ranges and rule numbers are different on purpose."),
    ('LOCAL 07', 'Read the answer from the app', (
        ('HTTP 200', 'The app answered', 'It does not mean allowed. You also get 200 when the action is deny.'),
        ('action', 'allow or deny', 'This is the decision. Read this word, not the HTTP number.'),
        ('matched_rule_number', 'Which rule decided', 'The number of the first rule that matched. null means no rule matched, so deny.')),
     'The app only checks a rule list. It sends no traffic to a database.',
     "TEACHER NOTE. In Local 06, 403 meant not allowed. Here HTTP 200 comes with both allow and deny, so say this aloud. The model covers one inbound source and one port. It has no outbound rules, no reply traffic, no security group, no route and no NAT gateway."),
)

# Week 15: Lab 5.1 in three parts, what to write down, and how to read a failure.
# This deck is public and Local 08 is not taught yet: no envelope-encryption answers here.
# The last page is the homework briefing for Weeks 16 and 17 (no class meeting for either).
# It has four rows, so that the mock exam on Tue 2 Mar is also on the page.
WEEK15_PLAIN = (
    ('LAB 5.1', 'Seven tasks in three parts', (
        ('Tasks 1–4', 'A key and a file', 'Make the key. Upload a file to S3 with it. Try to open the file in two ways.'),
        ('Task 5', 'The record', 'Open CloudTrail. Find an event that shows your key was used.'),
        ('Tasks 6–7', 'A key and a server', 'Give a server an encrypted copy of its disk. Then turn the key off and see what happens.')),
     'This lab takes about 75 minutes. That is all our lab time. Start it when you sit down.',
     "TEACHER NOTE. Task names follow the lab page in the AWS Module 5 deck (7 tasks). The lab page in AWS Academy says about 75 minutes. The LMS steps are the authority. Suggested pace from the start of class: tasks 1-4 done by 0:40, task 5 by 0:50, task 6 by 1:10, task 7 by 1:25."),
    ('LAB 5.1', 'Three notes for every task', (
        ('Action', 'What did you do?', 'For example: uploaded a file, opened a link, or started a server.'),
        ('Key', 'Was the key on or off?', 'Write Enabled or Disabled. In Task 7, write what you see before and after.'),
        ('Result', 'What did you see?', 'Write "worked", or copy the short error message.')),
     'Never write down or share a signed link, a password or a secret key.',
     "TEACHER NOTE. Leave this slide up during the lab. A signed (presigned) link works for anyone who has it until it stops working, so it must not go into notes, chat or screenshots. The notes help in Week 16; Local 08 does not ask students to hand them in."),
    ('LAB 5.1', 'It failed. Is that a mistake?', (
        ('Access denied', 'Who is asking?', 'A plain link has no signature. A signed link uses the permissions of the person who made it.'),
        ('No event yet', 'Wait, then refresh', 'It can take some minutes. Check the Region. Remove the Read-only filter.'),
        ('Server does not start', 'Look at the key first', 'Is the key on or off now? Then read what the task wanted you to see.')),
     'Some tests in this lab should fail. Read the task before you change anything.',
     "TEACHER NOTE. In this lab a failure can be the expected result, so ask what the task wanted first. CloudTrail Event history starts with the filter Read-only = false, which hides GenerateDataKey and Decrypt events. Turning a key off does not stop a server that is already running with its disk attached; the effect shows when AWS needs the key again. Turn the key on again only when the task says so. Do not schedule key deletion unless the lab page asks for it."),
    ('HOMEWORK', 'Two weeks of homework start on Tue 16 Feb', (
        ('Week 16', 'Keys and Local 08', 'Read the Week 16 slides at home. Then do your Part of Local 08. Turn in by Mon 1 Mar, 23:59.'),
        ('Week 17', 'Lab 6.1 and Local 09', 'Try to finish Module 6 and Lab 6.1 before the class on Tue 23 Feb. Then you can ask your questions in class. Local 09 closes on Mon 8 Mar, 23:59. No late work.'),
        ('Tue 23 Feb', 'Next class', 'Week 16 and Week 17 have no class meeting. Tue 23 Feb is the next class. It is the last teaching class.'),
        ('Tue 2 Mar', 'Mock exam', 'In the normal class time. Details will follow.')),
     'Open the Week 16 and Week 17 posts in Classroom. Both are homework from Tue 16 Feb.',
     "TEACHER NOTE. Use this page for the homework briefing at the end of the class. Week 16 and Week 17 have no class meeting: both are homework from Tue 16 Feb (schedule change of 1 Jan 2027). Lab 6.1 before Tue 23 Feb is an aim, not a deadline. For the key words, show page 4 of the Week 16 bridge. Do not teach the Local 08 answers. Tue 2 Mar is a mock exam in the normal class time; details will follow."),
)

# Week 16 (homework, no class meeting): words for the keys, a card activity for one
# student alone, and how to check a sentence. The full upload/read/key-state teaching
# is in the Week 16 workshop supplement, which students read at home.
# Students read the PDF, which has no speaker notes: every sentence a student needs
# is on a slide. The card activity is practice and is not graded.
WEEK16_PLAIN = (
    ('WORDS', 'Three things to keep apart', (
        ('KMS key', 'The main key (old name: CMK)', 'It stays inside AWS KMS. You cannot download it. KMS uses it when S3 asks.'),
        ('Data key', 'The working key', 'It locks and opens the data. KMS makes it and sends it to S3.'),
        ('Locked data key', 'The same key, locked', 'A copy of the data key, locked with the KMS key. Only KMS can unlock it.')),
     'AWS pages say "plaintext data key" for the open one and "encrypted data key" for the locked one.',
     "HOMEWORK NOTE. This is the KMS key you made in Lab 5.1: symmetric, made in KMS. The worksheet also says customer master key (CMK). That is the old name for a KMS key."),
    ('PRACTICE', 'Follow the four cards', (
        ('Make', 'Four paper cards', 'File, Data key, Locked data key, KMS key. Turn the File card over when it is locked.'),
        ('Set up', 'Three places', 'Write S3, KMS and Storage on three pieces of paper. The KMS key card never leaves KMS.'),
        ('Play alone', 'Two plays', 'You are S3, KMS and Storage. Play an upload. Then play opening the file one week later. Check with supplement slides 3 and 4.'),
        ('Stop and ask', 'After every step', 'Where is each card now? Which card do you throw away? Who can open the file?')),
     'This is practice. It is not graded. For the second play you may need one more empty card.',
     "HOMEWORK NOTE. You play all three roles yourself. Try the upload first without help. Then compare with supplement slide 3 and play it again. Do the same for opening the file later, with supplement slide 4. Rule of the game: the KMS key card never leaves KMS. For the second play you may need one more empty card. Think about why."),
    ('LOCAL 08', 'How to check a sentence', (
        ('Split', 'One idea at a time', 'A long sentence can hide a mistake. Cut it into short parts.'),
        ('Ask', 'Which key? Who? When?', 'Which key is it about? Who has it at this step? Is this an upload, or opening the file one week later?'),
        ('Check', 'Find it in the AWS page', 'Open the AWS page about SSE-KMS. The link is in the Local 08 README, under References. Look for the same step. Then decide.'),
        ('Your Part', 'Where to use this', 'C5R1: use this on your passage in Part 2a. C5R2: use it on your own answers. Part 2c is a spoken question: you do not write an answer.'),
        ('Need help?', 'Ask your teacher', 'Write a private comment in Classroom. Or ask in the class on Tue 23 Feb.')),
     'Try it: "At upload, KMS sends the KMS key to S3." Right or wrong? Check with page 4 of this deck.',
     "HOMEWORK NOTE. The practice sentence is not in the Local 08 worksheet. C5R1: use this method on your passage in Part 2a. C5R2: use it on your own answers before you turn in. Write in your own words. Part 2c is a spoken question: you do not write an answer."),
)


WEEK17_PLAIN = (
    ('WORDS', 'Five words for this week', (
        ('Log', 'A written record', 'It says what happened. Example: "Jane changed a security group at 10:05."'),
        ('Metric and alarm', 'A number and a limit', 'A metric is a number over time. An alarm checks that number against a limit.'),
        ('Rule and topic', 'Match, then send', 'An EventBridge rule matches an event. An SNS topic sends the message to your email.')),
     'In Lab 6.1, a rule watches for a change to a security group. Find it in the lab.',
     "HOMEWORK NOTE. Local 09 is a separate exercise about failed logins. Do not copy lab text into Local 09."),
    ('COUNTING', 'Same records, two ways to count', (
        ('Records', '12 lunch orders', 'The canteen writes one line for each order: the food and the time.'),
        ('Count by food', 'Rice 5 · Noodles 4 · Soup 3', 'You get three numbers, one for each food.'),
        ('Count by hour', '11:00 = 2 · 12:00 = 10', 'You get two numbers, one for each hour.')),
     'The 12 orders did not change. Which count helps the cook buy food?',
     "HOMEWORK NOTE. The thing you count by (food or hour) is called the aggregation key. The count by food helps the cook buy food. The count by hour helps the canteen plan its staff. This is an everyday example, not a Local 09 answer."),
    ('LAB 6.1', 'No alert? Check these three', (
        ('Email', 'Did you confirm?', 'AWS sends you a confirmation email. Click the link in it. Before that, no alert can arrive.'),
        ('Order', 'Filter first, test second', 'A metric filter counts only new events. Do the lab test again after the filter is ready.'),
        ('Time', 'Did you wait?', 'Logs need about 5 minutes, sometimes more. An alarm sends email only when its state changes.')),
     'Still no alert? Ask in a private comment, or bring a screenshot to class on Tue 23 Feb.',
     "HOMEWORK NOTE. CloudTrail logging must be on. Times are from the AWS documentation (about 5 minutes on average, not guaranteed). Follow the lab page in AWS Academy if it says something different. Hide keys, passwords and account numbers in screenshots."),
    ('LOCAL 09', 'Do only the Part for your room', (
        ('C5R2', 'Part 1 · writing', 'Answer questions 1–5 in your own words. 2–4 sentences each. You do not need Docker.'),
        ('C5R1', 'Part 2 · Docker', 'Follow the README steps 0–6. Copy your commands and the results. Then answer 2b in your own words.'),
        ('Everyone', 'Answer Sheet', 'Write in your Local09 Answer Sheet. Thai or English is fine. Say if you used AI.')),
     'C5R1: start Docker before Tue 23 Feb. If it does not work, you can still ask in class.',
     "HOMEWORK NOTE. The FLAG value is the same for everyone and gives no points. Your commands, results and explanation are what count."),
    ('DATES', 'Five dates to remember', (
        ('Tue 16 Feb', 'Homework starts', 'Week 16: KMS key ideas, Local 08. Week 17: Module 6, Lab 6.1, Local 09. There is no class meeting for these two weeks.'),
        ('Tue 23 Feb', 'Last teaching class', 'We do Lab 7.1. Try to finish Module 6 and Lab 6.1 before this class. Then you can ask your questions in class.'),
        ('Mon 1 Mar', 'Local 08 is due', 'Turn in by 23:59.'),
        ('Tue 2 Mar', 'Mock exam', 'In the normal class time. A separate task for the same date: finish all Security Foundations modules and labs.'),
        ('Mon 8 Mar', 'Three things are due', 'Local 09 and Local 10 close at 23:59. No late work. Finish the Course Assessment in AWS Academy too.')),
     'Details of the mock exam will follow. See a different date in AWS Academy? Tell your teacher early.',
     "HOMEWORK NOTE. Local 10 starts in the last teaching class, on Tue 23 Feb. AWS Academy work is turned in inside AWS Academy, not in Classroom. The mock exam on Tue 2 Mar is in the normal class time. Details will follow."),
)


WEEK18_PLAIN = (
    ('WORDS', 'Three words for today', (
        ('Event or incident', 'Is it a problem?', 'An event is anything that happens. An incident is an event that harms our system or data. Someone must act.'),
        ('Inbound rule', 'Who may come in?', 'A security group has a list of inbound rules. Each rule says what traffic may come in, and from where.'),
        ('0.0.0.0/0', 'Everyone', 'This means every IPv4 address in the world. Look for it when you read a rule.')),
     'Try it: a student logs in at 9 a.m. A stranger logs in as admin at 3 a.m. Event or incident?',
     "TEACHER NOTE. Both are events. The second one is probably an incident: someone must act now. The IPv6 word for everyone is ::/0."),
    ('LAB 7.1', 'Who does what in this lab?', (
        ('AWS Config', 'Records and checks', 'It keeps a record of the settings. It checks them with a rule.'),
        ('AWS Lambda', 'Runs our code', 'The code can change the security group, if its IAM role allows it.'),
        ('CloudWatch Logs', 'Keeps the messages', 'The code writes messages here. Read the messages and their times.')),
     'As you work, write one line for each: what did it do in my lab?',
     "TEACHER NOTE. Do not say what starts the function. Let students find that step in the lab and write down its name. Follow the AWS Academy page for all lab steps."),
    ('LAB 7.1', 'Nothing changed? Check three things', (
        ('Time', 'Did you wait?', 'Config can need a few minutes to see a change. Logs can need 5 to 10 minutes.'),
        ('Place', 'Right group, right Region?', 'Compare the security group name and the Region with the lab page.'),
        ('Role', 'Is the code allowed?', 'Look at the IAM role step again. Did you save it?')),
     'Refresh the page before you change anything. Then ask your teacher.',
     "TEACHER NOTE. Times are from the AWS documentation: Config records on a best-effort basis; Lambda logs can take 5 to 10 minutes to appear. Follow the lab page if it says something different."),
    ('LOCAL 10', 'Do only the Part for your room', (
        ('C5R2', 'Part 1 · writing', 'Answer questions 1–5 in your own words. 2–4 sentences each. You do not need Docker.'),
        ('C5R1', 'Part 2 · Docker', 'In the README, do A to C, then steps 0 to 7. Copy your commands and the results. Then answer 2b and 2c.'),
        ('Everyone', 'Answer Sheet', 'Write in your Local10 Answer Sheet. Thai or English is fine. Say if you used AI.')),
     'About 45–60 minutes at home. Your own words count, not perfect English.',
     "HOMEWORK NOTE. The FLAG value is the same for everyone and gives no points. Your commands, results and explanation are what count. The local lab is a small model: it does not use AWS Config, Lambda or a real security group."),
    ('FINISH', 'Before the course ends', (
        ('AWS Academy', 'Is everything done?', 'Check your Knowledge Checks and labs. Finish all modules and labs by Tue 2 Mar. The Course Assessment is due Mon 8 Mar, 23:59.'),
        ('Classroom', 'Local 08, 09 and 10', 'Local 08 is due on Mon 1 Mar at 23:59. Local 09 and Local 10 close on Mon 8 Mar at 23:59, with no late work. Check that you see "Turned in".'),
        ('Tue 2 Mar', 'Mock exam', 'In the normal class time. Details will follow.'),
        ('Your ideas', 'Tell your teacher', 'One thing that helped you. One thing to change for the next group.')),
     'A missing score, or a problem? Write a private comment before Mon 8 Mar, 23:59. Thank you!',
     "TEACHER NOTE. This is the last teaching class. Tue 2 Mar is a mock exam in the normal class time: say only that details will follow. Use the Course Assessment date in Classroom. Ask for the feedback in the last five minutes. Local 08 is still open, so do not show its answers today."),
)


def rect(slide, x, y, w, h, fill=WHITE, line=BORDER, line_pt=0.8):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line_pt:
        shape.line.color.rgb = line
        shape.line.width = Pt(line_pt)
    else:
        shape.line.fill.background()
    return shape


def text(slide, value, x, y, w, h, size=22, color=NAVY, bold=False, align=PP_ALIGN.LEFT):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0)
    tf.margin_top = tf.margin_bottom = Inches(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = value
    run.font.name = "Arial"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return shape


def base(prs, week, section, title, page):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG
    rect(slide, .58, .55, .08, .08, BLUE, BLUE, 0)
    text(slide, f"CLOUD / WEEK {week['n']:02d} · {section}", .78, .45, 9.2, .35, 15, DARK_BLUE, True)
    text(slide, title, .58, 1.02, 11.1, .7, 37, NAVY, True)
    slide.shapes.add_picture(str(LOGO), Inches(10.97), Inches(.35), width=Inches(1.75))
    day = CLASS_DAYS.get(week["n"], date(2026, 11, 3) + timedelta(weeks=week["n"] - 1))
    when = NO_CLASS.get(week["n"], day.strftime("%d %b %Y"))
    text(slide, f"KOSEN-KMITL | 02005097 Cloud Infrastructure and Security · {when}", .58, 7.12, 11.5, .2, 10.5, GREY)
    text(slide, str(page), 12.7, 7.12, .2, .2, 10.5, GREY, align=PP_ALIGN.RIGHT)
    return slide


def card(slide, x, width, kicker, headline, body, accent=BLUE, y=2.15, h=3.25):
    rect(slide, x, y, width, h)
    rect(slide, x, y, width, .09, accent, accent, 0)
    text(slide, kicker.upper(), x + .23, y + .25, width - .46, .28, 14, accent, True)
    text(slide, headline, x + .23, y + .72, width - .46, .77, 22, NAVY, True)
    text(slide, body, x + .23, y + 1.68, width - .46, h - 1.9, 18, GREY)


def band(slide, message):
    rect(slide, .58, 6.3, 12.16, .52, NAVY, NAVY, 0)
    text(slide, message, .83, 6.36, 11.65, .4, 16, WHITE, True)


def rows(slide, items, top=1.86, bottom=6.14, gap=.09):
    """Stacked rows for a page with four or five items (dates, closing checks)."""
    count = len(items)
    h = min(1.0, (bottom - top - gap * (count - 1)) / count)
    pad = (h - .6) / 2
    for i, (kicker, headline, body) in enumerate(items):
        y = top + i * (h + gap)
        accent = ORANGE if i % 2 else BLUE
        rect(slide, .58, y, 12.16, h)
        rect(slide, .58, y, .09, h, accent, accent, 0)
        text(slide, kicker.upper(), .9, y + pad, 3.55, .24, 14, accent, True)
        text(slide, headline, .9, y + pad + .28, 3.55, .32, 20, NAVY, True)
        text(slide, body, 4.65, y + .06, 7.85, h - .12, 17, GREY)


def notes(slide, week):
    try:
        slide.notes_slide.notes_text_frame.text = (
            "Original course bridge. Use the AWS Academy module and lab named on slide 1 as the "
            "primary teaching source. This bridge links that content to the course's local worksheet. "
            f"Week {week['n']:02d} Classroom Material and the Cloud course plan define the weekly sequence. "
            "For technical details, follow the current AWS Academy LMS instructions and the local worksheet."
        )
    except AttributeError:
        pass


def build_week(week):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    number = week["n"]

    slide = base(prs, week, "COURSE BRIDGE", week["title"], 1)
    text(slide, week.get("subtitle", "AWS Academy is the main lesson. This short deck connects it to our class work."), .58, 1.7, 11.9, .35, 19, GREY)
    card(slide, .58, 3.78, "Primary", "AWS Academy", week["aws"])
    card(slide, 4.77, 3.78, week.get("practice_label", "In class"), "Practice", week["practice"], ORANGE)
    card(slide, 8.96, 3.78, "Course work", "Local task", week["local"])
    band(slide, week["due"] + (" · Use only your assigned Part" if not week["due"].startswith("No Local") else ""))
    notes(slide, week)

    slide = base(prs, week, "CONCEPT LINK", "One path through the topic", 2)
    for i, (headline, body) in enumerate(week["concept"]):
        card(slide, .58 + i * 4.19, 3.78, f"Step {i+1}", headline, body, ORANGE if i == 1 else BLUE)
    band(slide, week["check"])
    notes(slide, week)

    slide = base(prs, week, week.get("flow_section", "CLASS FLOW"), week.get("flow_title", "What to do this week"), 3)
    labels = week.get("flow_labels", ("Before class", "In class", "After class"))
    for i, (kicker, headline, body) in enumerate(((labels[0], "Prepare", week["before"]),
                                                  (labels[1], "Work", week["during"]),
                                                  (labels[2], "Record", week["after"]))):
        card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
    band(slide, week.get("flow_band", "AWS work stays in AWS Academy · Local work stays in Classroom"))
    notes(slide, week)

    if supplement := SUPPLEMENTS.get(number):
        title, items, message = supplement
        slide = base(prs, week, "LOCAL WORKSHEET LINK", title, len(prs.slides) + 1)
        for i, (kicker, headline, body) in enumerate(items):
            card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
        band(slide, message)
        notes(slide, week)

    if number == 3:
        for section, title, cards, message, note in WEEK3_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 4:
        for section, title, cards, message, note in WEEK4_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 5:
        for section, title, cards, message, note in WEEK5_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 6:
        for section, title, cards, message, note in WEEK6_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 7:
        for section, title, cards, message, note in WEEK7_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 8:
        for section, title, cards, message, note in WEEK8_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 9:
        for section, title, cards, message, note in WEEK9_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number == 11:
        for section, title, cards, message, note in WEEK11_PLAIN:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            for i, (kicker, headline, body) in enumerate(cards):
                card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    if number in (12, 13, 14, 15, 16, 17, 18):
        for section, title, cards, message, note in {12: WEEK12_PLAIN, 13: WEEK13_PLAIN, 14: WEEK14_PLAIN, 15: WEEK15_PLAIN, 16: WEEK16_PLAIN, 17: WEEK17_PLAIN, 18: WEEK18_PLAIN}[number]:
            slide = base(prs, week, section, title, len(prs.slides) + 1)
            if len(cards) > 3:
                rows(slide, cards)
            else:
                for i, (kicker, headline, body) in enumerate(cards):
                    card(slide, .58 + i * 4.19, 3.78, kicker, headline, body, ORANGE if i == 1 else BLUE)
            band(slide, message)
            slide.notes_slide.notes_text_frame.text = note

    OUT.mkdir(exist_ok=True)
    target = OUT / f"Week{number:02d}_Cloud_Course_Bridge.pptx"
    prs.save(target)
    return target


def main():
    if not LOGO.exists():
        raise SystemExit(f"Missing template logo: {LOGO}")
    import sys
    requested = {int(arg) for arg in sys.argv[1:]}
    selected = [week for week in WEEKS if not requested or week["n"] in requested]
    if requested and len(selected) != len(requested):
        raise SystemExit(f"Unknown week number: {sorted(requested - {week['n'] for week in selected})}")
    paths = []
    for week in selected:
        path = build_week(week)
        paths.append(path)
        print(path)
    subprocess.run([
        "soffice", "-env:UserInstallation=file:///tmp/lo-cloud-weekly-bridges", "--headless",
        "--convert-to", "pdf", "--outdir", str(OUT),
        *[str(p) for p in paths],
    ], check=True)


if __name__ == "__main__":
    main()
