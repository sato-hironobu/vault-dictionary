# Lesson 7: A project skill

**Status:** todo

## Purpose

A skill automates a task that you repeat, as CI does, but with Claude doing the work.
After this lesson, adding a word from the book is one short request.

## Work in `dictionary`

- Make an `/add-word` skill in `.claude/skills/`. Input: the word and the sentence from the book.
  Claude writes the meaning, links related words, adds the source, and updates MOC.
- The skill must leave the vault in a state that passes CI (Lesson 5 checks).

## Claude Code features practiced

- Writing a skill (`SKILL.md`), building on your work experience
- Testing a skill with real words

## Note to write

`notes/06-skills-as-automation.md`: skills vs. CI. Who checks the work, and when.

## Done when

- [ ] `/add-word` adds a correct word file and CI stays green
- [ ] Note 06 is written

## Review memo

(write after the lesson)
