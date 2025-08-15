# LLM Testing Instructions for SU Women's Lacrosse Analysis

## Overview
This document provides instructions for systematically testing Large Language Models (LLMs) with sports statistics questions using the SU Women's Lacrosse 2024 season data.

## Setup
1. Use the generated prompt files in `prompts/llm_testing/`
2. Record responses in `results/llm_responses/response_template.json`
3. Follow the evaluation rubric in `results/llm_responses/evaluation_rubric.json`

## Testing Procedure

### For Each LLM (ChatGPT, Claude, Copilot):
1. Start a new conversation/session
2. Copy the entire prompt from the corresponding `.txt` file
3. Paste into the LLM interface
4. Record the complete response
5. Evaluate response using the rubric
6. Note any interesting observations or errors

### Question Categories:

#### Basic Questions (basic_01.txt - basic_10.txt)
- Test factual accuracy and simple calculations
- Focus on direct data extraction
- Evaluate numerical accuracy

#### Advanced Questions (advanced_01.txt - advanced_10.txt)
- Test analytical reasoning
- Evaluate metric definition and methodology
- Assess quality of insights

#### Coaching Questions (coaching_01.txt - coaching_10.txt)
- Test strategic thinking
- Evaluate actionable recommendations
- Assess practical applicability

## Evaluation Guidelines

### Accuracy Assessment:
- **High**: Factually correct, accurate calculations
- **Medium**: Mostly correct with minor errors
- **Low**: Significant errors or incorrect calculations

### Reasoning Assessment:
- **Excellent**: Clear methodology, justified assumptions, acknowledges limitations
- **Good**: Reasonable approach with some explanation
- **Fair**: Basic reasoning but lacks depth
- **Poor**: Unclear or flawed reasoning

## Key Research Questions to Address:
1. Which types of questions do LLMs handle best/worst?
2. How do different LLMs compare in sports analytics?
3. What prompt engineering techniques improve results?
4. Can LLMs provide actionable coaching insights?

## Expected Outputs:
- Completed response template with all LLM responses
- Comparative analysis of LLM performance
- Insights about LLM capabilities and limitations
- Recommendations for using LLMs in sports analytics

## Notes:
- Document both successful and failed attempts
- Note any prompt engineering that improves results
- Consider the practical value of insights, not just accuracy
- Look for patterns in LLM strengths and weaknesses
