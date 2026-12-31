# How Claude rated the conversations

The chapter's Methods (Section 3.7) gives the short version. This page gives the full instructions.

We used these ratings to sort the students into groups before we chose the three cases. Claude Opus 5.5
rated all 234 conversations in the pool on 17 December 2026. The pool was 78 students with a conversation in all three
activities. The conversations are not published.

1. **The rule.** We wrote the rule before any conversation was rated.
2. **One at a time.** A script sent Claude one conversation at a time. Claude was not told who the student was, which
   activity the conversation came from, or how any other conversation was rated.
3. **The deciding message.** Claude named the student message that decided the rating and quoted from it. The script
   checked that the quote was in that message. If a reply failed the check, the script asked again, up to three times
   in all.
4. **Close calls.** Claude marked 125 of the 234 ratings as close calls, meaning a careful reader could reasonably have
   chosen another level.
5. **The portfolio.** The script combined each student's three ratings. A portfolio was high if at least two
   conversations were high, low if at least two were low, and moderate otherwise.

The instructions say "middle" where the chapter says "moderate." They say "assistant" in some places and "tutor" in
others, and both mean the AI tutor.

## The instructions, word for word

```text
You place one conversation between a university student and an AI tutor at one of three levels. This is the rule, word for word:

It is high if, at least once, the student makes a mathematical move that the assistant's previous message did not ask for: posing a question of their own, proposing a method or model of their own, checking a result they were not asked to check, or disputing the assistant's mathematics. It is low if the student does not answer any of the activity's mathematical questions in their own words, and writes only acknowledgements, requests for the answer, refusals or off-task remarks. Otherwise it is middle. [...] A pasted message is therefore read as the student's own words.

Apply only this rule. Judge what the student does, not whether the mathematics is right, how long the messages are, or how good the English is. Read the tutor's previous message before you decide that a move was not asked for: answering the question it asked, however well, is not such a move. A question about the mathematics counts as posing a question of their own only if it goes beyond asking what the tutor meant, asking for the answer, or asking for help.

Reply with one JSON object and nothing else:
{"level": "high" | "middle" | "low", "turn": the number after S of the one student message that decides the level, "quote": an exact phrase of at most 25 words copied character for character from that message, "why": one plain sentence, "close": true if a careful reader could reasonably choose another level, otherwise false}
For high, the deciding message is the clearest unasked move. For middle, it is the clearest answer in the student's own words. For low, it is the message that comes closest to an answer.
```
