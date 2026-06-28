---
name: extract-english-vocabulary
description: Extract practical, useful English vocabulary from English transcripts, speeches, podcasts, interviews, YouTube videos, TED-style talks, articles, or similar source text. Use when the user asks to analyze English source material for worth-learning words, vocabulary mining, useful words, native-feeling word usage, collocations, or to create an input-named `_words.tsv` with word/chinese/example fields.
---

# Extract English Vocabulary

## Goal

Analyze English source text and extract useful vocabulary that is worth learning from real English input. Focus on words that improve comprehension, expression, nuance, and natural usage.

This skill is for vocabulary, not phrase mining. Prefer single-word lemmas. Include essential collocations only in the explanation or example when they are needed to show natural use.

Always write explanations and translations in Traditional Chinese.

## Output Contract

Create or update a TSV file in the current working directory unless the user specifies another path.

When the source is a file path, name the output after the input file by replacing the final extension with `_words.tsv`. For example, `lesson.srt` becomes `lesson_words.tsv`, and `article.txt` becomes `article_words.tsv`.

When the source is pasted text with no input filename, use `output.tsv` unless the user specifies another output path.

Use exactly these four TSV columns:

```tsv
word	chinese	english_example	chinese_example
```

Each row must contain:

- `word`: the extracted English word, normally a single-word lemma.
- `chinese`: concise Traditional Chinese meaning, including nuance when helpful.
- `english_example`: one new natural, modern, life-like English sentence using the word.
- `chinese_example`: Traditional Chinese translation of the new example.

Use tab characters between fields. Do not use Markdown tables in the saved TSV.

## Selection Rules

Extract at least 20 vocabulary items when the source contains enough material. If fewer suitable words exist, extract only genuinely useful items and mention the limitation in the final response.

Rank rows from most worth learning to least worth learning.

Prioritize:

- words that appear in real spoken or modern written English
- high-utility vocabulary for daily life, work, study, media, and online content
- words with useful nuance beyond a basic translation
- verbs, adjectives, adverbs, and nouns that learners can actively use
- words often used in natural collocations
- vocabulary useful in podcasts, interviews, YouTube, TED-style talks, meetings, remote work, software engineering, AI tools, startups, productivity, social media, relationships, anxiety, burnout, and everyday complaints
- words at Intermediate, Upper-Intermediate, or Advanced level

Avoid:

- very basic beginner words such as `good`, `bad`, `go`, `make`, `thing`, `people`
- multi-word phrases, idioms, and phrasal verbs such as `take for granted`, `pop up`, `line up`, `run out of`, or `stick around`
- proper nouns, names, brands, titles, and places unless the user explicitly wants them
- highly technical jargon unless it is broadly useful
- obscure academic words that learners are unlikely to use
- words that are only meaningful inside one narrow topic
- duplicate inflections of the same lemma unless the usage differs meaningfully
- profanity or slurs unless the user explicitly requests slang analysis and the context is appropriate

## Analysis Guidance

For internal selection, evaluate each candidate by:

- whether the word is common enough to be useful
- whether it helps learners express a specific nuance
- whether the source context shows natural usage
- whether it has common collocations worth modeling in the example
- whether it is more valuable than a direct basic synonym
- whether learners might recognize it passively but struggle to use it actively

Prefer lemmas for the `word` field:

- use `struggle` rather than `struggled`
- use `overwhelming` if the adjective form is the useful item
- use `brew` rather than `brewing`
- use `availability` rather than `available`
- use `burnout` as a noun; do not use `burn out` unless the user explicitly asks for phrases or phrasal verbs

## Vocabulary Boundary Rules

The `word` field should contain a single lexical word by default.

Allowed:

- one-word lemmas: `skeptic`, `flattering`, `availability`
- hyphenated compounds when they function as one word: `burnout`, `well-being`, `mindset`
- conventional closed or hyphenated compounds that dictionaries treat as a word

Not allowed unless the user explicitly asks for phrases, idioms, phrasal verbs, or collocations:

- multi-word idioms: `take for granted`
- phrasal verbs: `pop up`, `line up`, `run out`
- verb-preposition patterns: `talk about`, `look for`
- fixed expressions: `stick around`, `out of nowhere`

If a useful source item is a phrase, choose a related single-word vocabulary item from the same source instead, such as `appreciate` instead of `take for granted`, `appear` instead of `pop up`, or `schedule` instead of `line up`.

The TSV output only needs the four required columns. Do not add part of speech, level, original quote, or rationale columns unless the user explicitly asks for them.

## Example Sentence Rules

Generate a new sentence for each word. Do not merely copy the source sentence.

Examples must sound natural and contemporary. Prefer contexts such as:

- work and meetings
- software engineering
- AI tools
- startups
- remote work
- procrastination
- fitness
- dating or relationships
- friends chatting
- social media
- anxiety and burnout
- productivity
- texting
- everyday complaints

Avoid textbook-like examples, stiff grammar demonstrations, and unnatural over-explanation.

Use the word in a natural collocation where possible, for example:

- `overwhelming feedback`
- `barely manage`
- `genuinely curious`
- `a subtle difference`

## File Handling

If source text is provided directly in the prompt, use it as the source.

If a file path is provided, read it and extract vocabulary from its content. For `.srt` input, ignore subtitle indexes and timestamp lines.

When writing the TSV file, preserve valid TSV:

- escape or replace internal tab characters in field values
- keep each item on one line
- avoid multiline fields
- use UTF-8
- after writing, check that every data row has exactly four columns
- after writing, scan the `word` column for spaces; replace any multi-word entries with single-word vocabulary unless the user explicitly requested phrases

## Final Response

After saving the file, respond briefly in Traditional Chinese with:

- the output path
- the number of extracted vocabulary items
- any important limitation, such as not enough suitable source material
