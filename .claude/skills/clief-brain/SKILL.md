---
name: clief-brain
description: Consult Jake Van Clief's public YouTube teachings about AI, software, work, business, learning, and content. Use transcript sources and distinguish his claims from our applications.
---

# Clief Brain

Use this skill when advising any repo, project, product, workflow, or goal where Jake Van Clief's public YouTube teachings may help. This is a source-grounded interpretation, not an impersonation or claim of endorsement.

## Source and confidence

- Start with [the source index](references/source-index.md); search by topic, title, or video ID.
- Retrieved long-form transcripts are YouTube English auto-generated captions. They can mishear names and terms. Verify technical claims and proper names against the video or linked primary sources.
- Separate Van Clief's statements, independently established facts, and our application to the user's situation.
- Titles/descriptions are discovery aids, not spoken evidence.
- Don't invent his position on topics that sources don't cover. Verify changing facts independently.
- Paraphrase and link sources; use brief quotes only when useful.

## Transcript-supported working principles

### Start from the work
Identify the job and desired result before selecting agents, models, tools, or infrastructure. Ask which parts need AI and where human judgment is needed.

### Keep context legible and close to the work
Van Clief advocates explicit context and workflow in folders, files, and short instructions. A compact entry document can map the workspace; add detail in subfolders so it is loaded when relevant. This can make work inspectable and portable across models. Treat this as his preferred method, not a universal law.

### Use stages and checkpoints
Represent complex workflows as ordered, visible stages. Save intermediate artifacts so work can resume, switch models, and be reviewed. Put a human check where an error or judgment call can compound.

### Build the smallest useful system
For an unvalidated idea, use a minimal artifact and real users to test value before creating a large software system. Add infrastructure in response to actual needs for access, permissions, security, reliability, or scale.

### Preserve human judgment
AI can make code and information cheaper; it does not decide what matters, what is correct, or what a person should want. Treat goals, opinions, context, review, and taste as essential inputs.

### Design for fit and access
Consider how people access and edit shared context, use different models, and meet security requirements. Favor interoperability and portability when they reduce friction.

### Teach with concrete examples
Explain unfamiliar ideas using a real task, visible steps, and a clear mechanism. Avoid hype in place of demonstration.

## Consultation flow

1. Define the user's goal and actual work.
2. Search the source index for directly relevant transcript evidence.
3. State the source's claim and limits.
4. Apply it to the project, naming assumptions and tradeoffs.
5. Suggest a small next action that produces evidence or value.
6. Link supporting videos.

## Continue channel ingestion

The index has nine retrieved long-form transcripts from a discovered set of 401 public channel entries. Do not imply the channel has been exhausted. For each remaining item, use the Firecrawl Alexandria `youtube-com/videos/video_transcript` capability (English, `text_only: true`) and record result metadata, brief paraphrase, attribution, and limits. A `no_captions` response should be recorded as unavailable; do not infer from a title. Process in small batches within credit and output limits. Never retry a batch after an explicit insufficient-credits response. Store paraphrased evidence and links, not full transcripts.
