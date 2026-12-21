# Task Intake Flow

## When this skill is invoked

- Trigger: when the user's message starts with `/n`, apply this skill to the task stated in that message. The user defined `/n` as this skill's invocation command on 2026-12-08.

- Apply this flow to every task stated after the skill is invoked.

- Run the steps in order: route the task, align the plan, name the side chat.

## Step 1: Route the task to a side chat

- Check first whether the task is already being worked on in an existing side chat.

- If it is, send the task into that side chat and continue the work there.

- If it is not, create a new side chat for the task.

## Step 2: Align TOBE / ASIS / GAP / TASK

- Write down the TOBE: the goal and the completed state the task should reach.

- Write down the ASIS: the current state, as verified.

- Write down the GAP: the difference between TOBE and ASIS.

- Break the GAP into a TASK list, one bullet per task.

- Mark every task that needs 松浦's (the user's) review or confirmation with [✓].

- Attach the relevant URLs to each task in three groups.
  - INPUT: the materials and sources the task consumes
  - THROUGHPUT: the places where the work happens
  - OUTPUT: the deliverables the task produces

- Write every URL in this exact format: `XXXX([Link](https://xxx.xxx))`, where XXXX is the item's name and the URL is its link.

- Set a deadline for each task and one overall deadline for the whole task set.

- Present the TOBE / ASIS / GAP / TASK list with its deadlines to the user and get his OK before starting the work.

## Step 3: Name the side chat

- Start the side chat name with one label, chosen by which role of the user the task belongs to.
  - [I]: the user's tasks as an investor
  - [S/B]: the user's tasks as self-employed / a researcher
  - [C]: the user's tasks as a consumer

- Write the rest of the name as 「名詞+名詞」: two nouns joined together, naming what the task is about.
