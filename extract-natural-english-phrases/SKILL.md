---
name: extract-natural-english-phrases
description: Extract practical, natural, native-sounding English phrases and reusable spoken expressions from English transcripts, speeches, podcasts, interviews, YouTube videos, TED-style talks, or similar source text. Use when the user asks to analyze an English transcript for useful phrases, native speaker feel, spoken English expressions, phrase mining, English learning TSV output, or to create an input-named `_phrases.tsv` with phrase/chinese/example fields.
---

# Extract Natural English Phrases

## Goal

Analyze English transcript text and extract practical spoken phrases or expressions that help learners sound more natural. Focus on reusable multi-word expressions, sentence frames, collocations, and emotionally/socially useful phrasing rather than isolated vocabulary.

Always write explanations and translations in Traditional Chinese.

## Output Contract

Create or update a TSV file in the current working directory unless the user specifies another path.

When the source is a file path, name the output after the input file by replacing the final extension with `_phrases.tsv`. For example, `lesson.srt` becomes `lesson_phrases.tsv`, and `podcast-transcript.txt` becomes `podcast-transcript_phrases.tsv`.

When the source is pasted text with no input filename, use `output.tsv` unless the user specifies another output path.

Use exactly these four TSV columns:

```tsv
phrase	chinese	english_example	chinese_example
```

Each row must contain:

- `phrase`: the extracted English phrase or expression.
- `chinese`: concise Traditional Chinese meaning.
- `english_example`: one new natural, modern, life-like English sentence using the phrase.
- `chinese_example`: Traditional Chinese translation of the new example.

Use tab characters between fields. Do not use Markdown tables in the saved TSV.

## Extraction Rules

Extract at least 15 phrases when the transcript contains enough material. If fewer than 15 suitable phrases exist, extract only the genuinely useful ones and mention the limitation in the final response.

Rank rows from most worth learning to least worth learning.

Prioritize:

- native-speaker spoken English
- practical everyday or workplace expressions
- reusable multi-word expressions
- sentence frames that learners can adapt
- natural collocations with clear spoken feel
- emotional, social, persuasive, motivational, or professional phrasing
- varied everyday contexts such as family, friends, errands, travel, food, hobbies, health, texting, social media, dating, fitness, money, daily complaining, and casual plans
- expressions common in podcasts, interviews, YouTube, TED-style talks, meetings, remote work, software engineering, AI tools, startups, productivity, texting, burnout, fitness, relationships, and casual complaints
- expressions useful in software engineer interviews, including behavioral interviews, system design discussions, coding interviews, project deep-dives, and recruiter screens

Avoid:

- beginner phrases such as `thank you`, `good job`, `how are you`, `nice to meet you`
- isolated basic vocabulary
- highly academic or obscure wording
- specialist jargon unless it is broadly reusable in workplace conversation
- overly formal written English
- phrases that rarely appear in natural speech
- duplicate meanings or near-duplicate expressions

## Analysis Guidance

For internal selection, evaluate each candidate by:

- whether a native speaker would actually say it
- whether it has a reusable pattern or collocation
- whether it improves spoken fluency beyond dictionary vocabulary
- whether it can be used in daily life or modern work contexts
- whether it has a clear pragmatic tone such as casual, professional, emotional, motivational, persuasive, sarcastic, or social
- whether its level is Intermediate, Upper-Intermediate, or Advanced

The TSV output only needs the four required columns. Do not add tone, level, original quote, or rationale columns unless the user explicitly asks for them.

## Example Sentence Rules

Generate a new sentence for each phrase. Do not merely copy the transcript sentence.

Examples must sound like real people talking. Prefer contemporary contexts such as:

- meetings and workplace communication
- software engineering work
- software engineer interview conversations, especially interviewer/candidate dialogue
- coding interviews, system design interviews, behavioral interviews, project deep-dives, and recruiter screens
- AI tools
- startups
- remote work
- procrastination
- fitness
- dating or relationship conversations
- friends chatting
- social media
- anxiety and burnout
- productivity
- texting
- everyday complaints

Keep office, meeting, client, project, deadline, launch, vendor, team, coding interview, and system design examples to a minority of the output unless the transcript itself is mostly about work or interviewing.

Avoid textbook-like examples, stiff grammar demonstrations, and unnatural over-explanation.

Interview-style examples are allowed. Keep them concise and natural, such as:

- `Interviewer: Can you walk me through your approach? Candidate: Sure, I would start by clarifying the constraints.`

Even when using dialogue, keep the entire `english_example` and `chinese_example` fields on one TSV line.

## File Handling

If transcript text is provided directly in the prompt, use it as the source.

If a transcript file path is provided, read it and extract phrases from its content. For `.srt` input, ignore subtitle indexes and timestamp lines.

When writing the TSV file, preserve valid TSV:

- escape or replace internal tab characters in field values
- keep each phrase on one line
- avoid multiline fields
- use UTF-8

## Final Response

After saving the file, respond briefly in Traditional Chinese with:

- the output path
- the number of extracted phrases
- any important limitation, such as not enough suitable transcript material
