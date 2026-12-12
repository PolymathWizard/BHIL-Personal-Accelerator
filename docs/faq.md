# Questions people ask

## About the idea

### Will this make me ten times more productive?

No, and nothing honest will promise that. What it can do is find the one to three tasks in your week that are frequent, templated, easy to check and low risk, where handing the work over with a review step is a realistic prospect. The method calls those 10X candidates. Everything else gets a more modest recommendation, and some things are marked Keep human.

### I am not technical. Is this for me?

Yes. The Beginner path uses any chat assistant and one prompt. The first setup is a six-line note about your work. Nothing at that level needs an install, a connection to your email or any code.

### I already use AI every day. What do I get?

A level placement based on evidence, a ranked list that shows which of your current uses are worth systematising, and a plan for the next rung: Projects if you keep re-explaining your work, skills and schedules if your Projects are working, review and guardrails if you already build things.

### Why does it score my level from samples instead of asking me?

Because people misjudge their own fluency, in both directions, and an assistant asked to rate you tends to agree with you. Your own rating is recorded and shown beside the observed score. It is not added in.

### Why did it place me a level lower than my score?

Fewer than four of the six areas rested on something that was actually seen. The package is built one level down until you show an artifact: a saved prompt, a Project, a skill, a log. It takes a minute to fix and you can ask to be re-placed.

## About the scoring

### Can I change the weights?

Yes, at the start of a run, in the open. The change is written into your package. You cannot change them after your tasks are listed, because by then you know which answer you would like.

### A task I care about scored low. Is the tool wrong?

Check the inputs first, especially checkability and safety. If they are right, the low score is telling you something real: the task is hard to verify, risky to get wrong or different every time. If you still think the rules are wrong, open a rubric challenge issue with the arithmetic line.

### Why is a high-scoring task marked Keep human?

A gate applied. Gates can lower a result and never raise one. The five are: regulated data with no approved tool, work at the edge of what AI does reliably, your core expertise, output you cannot cheaply check, and actions that cannot be undone. The report names the gate and the reason.

### Where do the "hours back" numbers come from?

Today's hours multiplied by an assumed share of time saved: 90 percent for Automate, 60 for Build, 30 for Assist. They are planning assumptions and every table labels them INFERENCE. The 30-day re-audit replaces them with what you measured.

### The assistant's arithmetic looks off.

Chat assistants make arithmetic slips. The prompts ask for the working so you can check a row. For exact numbers use the Leverage Finder page or `accelerate.py score`. They compute with code.

## About privacy

### What does it read?

Only what you say yes to in a consent table that defaults to no. At Beginner that is the conversation and what you paste. File names, chat titles and connected apps come in only at higher levels and only with your yes.

### Does anything leave my computer?

The command line tools and the Leverage Finder page make no network calls. A chat assistant or the skill runs inside your AI tool, so what you type there is handled under that tool's terms, like any other chat.

### Can I use this at work?

Check your employer's AI policy first. The method asks about it in the second prompt. If client or regulated data is involved, describe those tasks instead of pasting them, and expect them to be marked Keep human until there is an approved tool.

### What should I never paste?

Passwords, API keys, bank or card details, and health, legal or personnel records about other people. See [privacy and guardrails](privacy.md).

## About second brains

### Do I need a note-taking app?

No. At Beginner the whole "second brain" is one note about your work that you paste into chats. Switching apps feels like progress and rarely is.

### I have thousands of saved notes and links. What now?

Stop saving for 30 days. Pick one topic you actually need and have an AI compile what you already have into a single page you check and keep. Judge the system by what it helps you produce. See [second brain](second-brain.md).

## About the project

### Does it work without Claude?

The prompts and the Leverage Finder work with any assistant and any browser. The command line tools need only Python. The skill follows an open format that several tools read. Steps that use connectors, scheduled tasks or subagents assume Claude and need translating elsewhere.

### How is this different from a prompt library?

A prompt library gives everyone the same prompts. This starts from your own tasks, decides which ones deserve a prompt at all, writes the prompts from your examples, and tells you which work to leave alone.

### Can I use it with clients or in a workshop?

Yes. Code is MIT and content is CC BY 4.0, so commercial use is allowed with credit. The fluency competency names come from a framework with its own licence, credited in `NOTICE.md`. Check that licence if you plan to reuse more than the names.

### How do I report a problem or suggest something?

Use the issue forms in the repository: a correction, a rubric challenge or a suggestion.
