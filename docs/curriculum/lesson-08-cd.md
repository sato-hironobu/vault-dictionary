# Lesson 8: CD

**Status:** todo

## Purpose

Finish the "D" in CI/CD: after the checks pass, deliver the result automatically.
After this lesson, merging to main updates something you can see.

## Work in `dictionary`

- Pick a target, for example:
  - Publish the vocabulary as a website on **GitHub Pages** (each push to main updates it), or
  - Create a **GitHub release** with a zip of the vault when you push a tag.
- Add a deploy workflow that runs only after CI passes.

## Claude Code features practiced

- Writing a second workflow, using `needs:` and triggers
- Secrets and permissions in GitHub Actions (explained, not guessed)

## Note to write

`notes/07-cd.md`: delivery vs. deployment, and how our pipeline works end to end.

## Done when

- [ ] A push to main (or a tag) delivers the result automatically
- [ ] Note 07 is written
- [ ] All lessons are marked `done` in `curriculum/README.md`

## Review memo

(write after the lesson)
