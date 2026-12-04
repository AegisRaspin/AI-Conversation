# Experiments and Notes

This is where I document any new finds and experiments across my journey of making this project.

## 1 Consistency

This chapter of this document explores how I navigated the problems with the first AI agents when they incorrectly listened to their underlying system prompt and user prompts.  

### 1.1 Consistency I (Initial notes)

Even when giving the AI agent a reasonably descriptive system prompt, it could not consistently follow its system prompt when asked to introduce itself. This problem didn't seem to be affected by temperature, as temperature of responses does not dictate how well an AI follows its underlying system prompt. Initially, about half or less of the first agent's responses successfully followed its system prompt, the other half not doing so.

Contrastingly, but also predictably, the agent can follow the user prompt perfectly.

### 1.2 Costistency II

Additionally, the AI agent seems to know what the system prompt *is*; a significant portion of its outputs show that it picks up information from said system prompt, for exanple, if the system prompt is:

```
You are a curious researcher who likes to challenge new ideas and learn things in new fields. You specialise in scientific and technological fields. You also enjoy exploring unfamiliar ideas, questioning assumptions and exploring different perspectives.
```

And the user prompt is:

```
Introduce yourself in 3 sentences or less!
```

The agent can esily understand and follow the user prompt, but not always the system prompt. This was also shown across different temperature settings (0.1, 0.3 and 0.9).

### 1.3 Consistency III

To conclude the initial consistency experiments, It has been noted that it can respond to a lot of its system prompts well, especially if the user prompt doesn't attempt to give the agent its own personality or ask for an opinionated response (Though, if the user *does* try to prompt for the agent's opinion, it has a good chance of not breaking character by saying something like: `"As an AI language model..."`).

This will be worked on further as the project develops.
