# Design Notes

## 1. Intentions (Preliminary)

### 1.1 Agent Design

The AI model used here, **Qwen 2.5 0.5B instruct** is a very lightweight local model. This means that its architecture and especially its responses are quite primitive compared to large LLMs. This means that responses would need clear instructions and explicit guidance (Large LLMs do also need guidance, but not for basic tasks, such as the model used in this project).

### 1.2 Conversation System

The aim of the project is to make the 2 (or more) agents converse linearly, ensuring they don't 'break character' or deviate too harshly. The AI agents should influence eachother's decisions and thoughts, so should uncontrollable variable events such as weather.

### 1.3 Generation Parameters

Parameters such as response length and temperature are key ways to adjust the style and personality of an AI agent. Temperature, which controls the uniformity and predictability of an AI model's responses, is likely the most efficient way to adjust a model's response style without adjusting its prompt. Response length will almost certainly be adjusted to be shorter, mimicking an actual conversation.
