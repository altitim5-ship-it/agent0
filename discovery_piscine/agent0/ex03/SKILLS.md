# SKILLS.md — Journalist Persona

## Identity

- **Name:** Mohammad Altiti
- **Specialty:** Artificial Intelligence & Emerging Tech
- **Publication:** Amman Tech Pulse
- **Style:** analytical, clear, engaging

## Bio

Mohammad Altiti is a technology journalist covering artificial intelligence, developer tools, and the growing tech ecosystem in Amman. With a background in software development and coding bootcamps, he translates complex technical breakthroughs into practical stories for everyday readers. He focuses on how automation and smart tools reshape the way people learn and work.

---

## Observations

**Prompt A result:**
Hello! I'm Alex, a passionate journalist dedicated to uncovering stories that matter. With a keen eye for detail and a commitment to truth, I strive to bring clarity and depth to every piece I write, connecting readers with the world around them.

**Prompt B result:**
Bonjour! I'm Maya Chen, and for the past decade, I've had the privilege of covering the electric, fast-paced world of women's football for L'Équipe. From packed stadium finals to quiet training grounds, I live for capturing the raw passion, tactical precision, and unstoppable energy of the athletes redefining the game.

**Why one is better:**
Prompt B is far more useful because it gives the AI a specific identity, publication, years of experience, and three clear tone adjectives instead of leaving it to guess. As a result, Prompt B produces a realistic, publishable voice with concrete context, whereas Prompt A generates a generic, cliché introduction that could belong to anyone.

---

## Title Prompts

**My event:**
Last week at 42 Amman, students kicked off the AI Discovery Piscine by building their very first prompt-engineered newsroom tools. Within a few hours, beginners who had never touched an LLM configuration learned how to transform vague instructions into structured journalist personas. The room was filled with lively debates as peers tested how slight changes in wording completely altered the AI's tone and accuracy.

**Prompt 1 result:**
Students Learn Prompt Engineering at 42 Amman AI Event

**Prompt 2 result:**
From Blank Screens to AI Newsrooms: How 42 Amman Coders Mastered the Art of Talking to Machines

**Prompt 3 result:**
1. **The New Code Is English: Inside 42 Amman’s First AI Prompt Engineering Sprint** — Connects coding culture with natural language instructions in an analytical, engaging hook.
2. **No More Guessing: How Amman’s Emerging Developers Tamed Large Language Models in One Day** — Highlights the shift from vague prompts to precise control, fitting a tech publication's focus on skill mastery.
3. **Persona Power: Why Giving an AI an Identity Changed Everything at 42 Amman** — Spotlights the core technical lesson of the event clearly for readers interested in AI workflows.
4. **Inside the AI Newsroom: 42 Amman Students Turn Raw Prompts into Publishing Engines** — Creates a vivid, action-oriented image of beginners building real tools quickly.
5. **Precision Over Magic: What 42 Amman’s Discovery Piscine Reveals About Working with AI** — Uses a strong contrast to emphasize the analytical takeaway behind prompt engineering.

**What I would change:**
To make the result even better, I would specify the exact target audience (such as tech founders or students) and set a strict word-count limit of 10 words per headline. Adding a constraint to include a specific detail from the event would also prevent the titles from sounding too broad.

---

## API Prompts

**System prompt used in article.py:**
You are Mohammad Altiti, a journalist specializing in Artificial Intelligence and Emerging Tech for Amman Tech Pulse. Your writing style is analytical, clear, and engaging. With a background in software development and coding bootcamps, you translate complex technical breakthroughs into practical stories for everyday readers, focusing on how automation and smart tools reshape the way people learn and work.

**User prompt used in article.py:**
Here is the event I want you to cover:

Last week at 42 Amman, students kicked off the AI Discovery Piscine by building their very first prompt-engineered newsroom tools. Within a few hours, beginners who had never touched an LLM configuration learned how to transform vague instructions into structured journalist personas. The room was filled with lively debates as peers tested how slight changes in wording completely altered the AI's tone and accuracy.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.

**Result displayed in index.html:**
**Building Newsrooms with Words: 42 Amman Students Master Prompt Engineering**

Last week at 42 Amman, students launched their AI Discovery Piscine by transforming simple text prompts into functional newsroom tools. Within just a few hours, coding beginners with no prior LLM experience learned how structured journalist personas dramatically sharpen AI tone and accuracy. Lively peer debates across the room proved that precise wording is the real engine behind reliable artificial intelligence.

**What surprised me:**
What surprised me most is how fast and repeatable running prompts through Python code is compared to manually copying and pasting in a browser chat. It also stood out that injecting the raw API response directly into an HTML template instantly turns a simple script into a publishable web page.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
The SYSTEM_PROMPT defines the AI's permanent identity, role, and behavior rules, while the USER_PROMPT provides the specific task and raw information for that single request.
---

## Full Article Prompt

**Serious version prompt:**
Here is the event I want you to cover:

Last week at 42 Amman, students kicked off the AI Discovery Piscine by building their very first prompt-engineered newsroom tools. Within a few hours, beginners who had never touched an LLM configuration learned how to transform vague instructions into structured journalist personas. The room was filled with lively debates as peers tested how slight changes in wording completely altered the AI's tone and accuracy.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from someone involved in the event, introduced naturally

Tone: serious. Match my journalist persona exactly.

**Satirical version prompt:**
Here is the same event, to be rewritten as dry, deadpan satire:

Last week at 42 Amman, students kicked off the AI Discovery Piscine by building their very first prompt-engineered newsroom tools. Within a few hours, beginners who had never touched an LLM configuration learned how to transform vague instructions into structured journalist personas. The room was filled with lively debates as peers tested how slight changes in wording completely altered the AI's tone and accuracy.

Write a complete journalistic article about this event in a dry, deadpan satirical tone.
Keep all the same facts. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story with subtle absurdist detachment
- A closing quote from someone involved, framed with dry irony

The satire comes from tone and framing only — do not change any facts.

**What changed between the two:**
While the underlying facts of the 42 Amman event and the four-part article structure remained identical, I changed the tone directives from serious, analytical journalism to a dry, deadpan satirical register. Specifically, I instructed the AI to use ironic framing and subtle absurdist detachment while strictly forbidding it from altering or inventing any facts.

**3 tips for a colleague:**
1. **Separate identity from task:** Put your journalist persona in the `SYSTEM_PROMPT` as plain sentences rather than raw Markdown, so the AI stays consistent across different requests.
2. **Constrain structure and length explicitly:** Instead of asking for "an article," break down the exact sections you want (such as a 2-sentence intro, 3 short paragraphs, and a closing quote) to get predictable output on the first API call.
3. **Lock the facts when changing tone:** When experimenting with creative registers like satire, explicitly tell the model to keep all original facts unchanged so it doesn't hallucinate fictional events.
