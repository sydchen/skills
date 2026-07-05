---
name: extract-japanese-vocabulary
description: Extract practical, useful Japanese vocabulary from Japanese transcripts, subtitles, podcasts, interviews, YouTube videos, articles, manga/anime dialogue, social posts, or similar source text. Use when the user asks to analyze Japanese source material for worth-learning words, vocabulary mining, useful Japanese words, readings, natural usage, or to create an input-named `_words.tsv` with Japanese vocabulary, readings, Traditional Chinese meanings, and examples.
---

# Extract Japanese Vocabulary

## Goal

Analyze Japanese source text and extract useful vocabulary that is worth learning from real Japanese input. Focus on words that improve comprehension, expression, nuance, and natural usage.

This skill is for vocabulary, not sentence mining or phrase mining. Prefer dictionary forms and reusable lexical items. Include short fixed expressions only when they are common enough to behave like one vocabulary item.

Always write explanations and translations in Traditional Chinese.

## Output Contract

Create or update a TSV file in the current working directory unless the user specifies another path.

When the source is a file path, name the output after the input file by replacing the final extension with `_words.tsv`. For example, `lesson.srt` becomes `lesson_words.tsv`, and `article.txt` becomes `article_words.tsv`.

When the source is pasted text with no input filename, use `output.tsv` unless the user specifies another output path.

Use exactly these five TSV columns:

```tsv
word	reading	chinese	japanese_example	chinese_example
```

Each row must contain:

- `word`: the extracted Japanese vocabulary item in its natural written form.
- `reading`: hiragana reading for kanji or mixed-script words; repeat the word for pure kana items.
- `chinese`: concise Traditional Chinese meaning, including nuance when helpful.
- `japanese_example`: one new natural, modern, life-like Japanese sentence using the word.
- `chinese_example`: Traditional Chinese translation of the new example.

Use tab characters between fields. Do not use Markdown tables in the saved TSV.

## Selection Rules

Extract at least 20 vocabulary items when the source contains enough material. If fewer suitable words exist, extract only genuinely useful items and mention the limitation in the final response.

Rank rows from most worth learning to least worth learning.

Only extract vocabulary items that actually appear in the source text. You may normalize an item to its dictionary form, but do not add related synonyms, topical associations, or extended vocabulary that does not appear in the source.

Prioritize:

- words that appear in real spoken or modern written Japanese
- high-utility vocabulary for daily life, work, study, media, online content, travel, relationships, hobbies, and everyday complaints
- verbs, i-adjectives, na-adjectives, adverbs, nouns, counters, and common compounds that learners can actively use
- words with nuance that is not obvious from a direct Chinese translation
- words often used in natural collocations or common grammar patterns
- vocabulary useful in YouTube, podcasts, interviews, dramas, anime, manga, social media, workplace conversation, school life, productivity, anxiety, burnout, and casual chatting
- practical JLPT N4-N2 vocabulary first; include N5 items only when they are not overly basic but remain high-frequency and useful, and include N1 items only when they are common in modern Japanese input

Avoid:

- very basic beginner words such as `私`, `人`, `行く`, `いい`, `もの`, `これ`, `それ`
- full sentences, long clauses, and overly broad grammar patterns
- proper nouns, names, brands, titles, and places unless the user explicitly wants them
- obscure literary words, historical terms, or academic jargon that learners are unlikely to use
- highly technical jargon unless it is broadly useful
- words that are only meaningful inside one narrow topic
- duplicate inflections of the same lemma unless the usage differs meaningfully
- profanity or slurs unless the user explicitly requests slang analysis and the context is appropriate

## Analysis Guidance

For internal selection, evaluate each candidate by:

- whether the word is common enough to be useful
- whether the source context shows natural Japanese usage
- whether it helps learners express a specific nuance
- whether it has a reading that learners are likely to need
- whether it has common collocations worth modeling in the example
- whether learners might recognize it passively but struggle to use it actively

Prefer dictionary forms for the `word` field:

- use `困る` rather than `困った`
- use `難しい` rather than `難しかった`
- use `静か` rather than `静かな`
- use `確認する` rather than `確認した` when the source uses it as a verb
- use `無理` rather than `無理だった`

For `する` verbs, use the full dictionary form when the verbal use is the useful vocabulary item:

- use `確認` only when the noun usage is intended

For words with multiple possible readings, choose the reading that matches the source context. If the context does not make the reading reasonably clear, avoid the item or choose the most common reading only when it clearly fits the sentence.

## Vocabulary Boundary Rules

The `word` field should contain one Japanese lexical item by default.

Allowed:

- single words and dictionary forms: `困る`, `懐かしい`, `確認`
- common compounds: `締め切り`, `人間関係`, `体調不良`
- set adverbs or connective words: `結局`, `意外と`, `ちなみに`
- short, common expressions that behave like vocabulary items: `仕方ない`, `気まずい`

Not allowed unless the user explicitly asks for phrases, idioms, grammar patterns, or sentence mining:

- full sentence patterns: `〜たほうがいい`, `〜わけではない`
- long expressions: `どうしたらいいかわからない`
- complete clauses copied from the source
- grammar-only items without a concrete vocabulary meaning

If a useful source item is too phrase-like, choose the most reusable vocabulary item inside it instead.

The TSV output only needs the five required columns. Do not add part of speech, JLPT level, original quote, or rationale columns unless the user explicitly asks for them.

## Example Sentence Rules

Generate a new Japanese sentence for each word. Do not merely copy the source sentence.

Examples must sound natural and contemporary. Prefer contexts such as:

- friends chatting
- texting and social media
- work and school
- errands and travel
- food, health, fitness, hobbies, and home life
- relationships and family
- procrastination, anxiety, burnout, and everyday complaints
- interviews, podcasts, YouTube, dramas, anime, and manga-style casual dialogue

Avoid textbook-like examples, stiff grammar demonstrations, unnatural over-explanation, and examples that are too formal unless the word itself is formal.

Use the word in a natural collocation or sentence pattern where possible, for example:

- `予定を確認する`
- `体調が悪い`
- `意外と難しい`
- `締め切りに間に合う`

## File Handling

If source text is provided directly in the prompt, use it as the source.

If a file path is provided, read it and extract vocabulary from its content. For `.srt` input, ignore subtitle indexes and timestamp lines.

When writing the TSV file, preserve valid TSV:

- escape or replace internal tab characters in field values
- keep each item on one line
- avoid multiline fields
- use UTF-8
- after writing, check that every data row has exactly five columns
- after writing, scan the `word` column for full sentences or long phrases; replace them with focused vocabulary items unless the user explicitly requested phrase or sentence mining

## Final Response

After saving the file, respond briefly in Traditional Chinese with:

- the output path
- the number of extracted vocabulary items
- any important limitation, such as not enough suitable source material
