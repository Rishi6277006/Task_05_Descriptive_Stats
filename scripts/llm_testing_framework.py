#!/usr/bin/env python3
"""
LLM Testing Framework for SU Women's Lacrosse Statistics
Tests various LLMs with structured prompts and evaluates responses
"""

import json
import csv
import time
from datetime import datetime
from pathlib import Path
import sys

class LLMTestingFramework:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.data = None
        self.questions = {}
        self.responses = {}
        self.load_data()
        self.load_questions()
        
    def load_data(self):
        """Load the extracted lacrosse statistics data"""
        try:
            with open(self.data_path, 'r') as f:
                self.data = json.load(f)
            print(f"Loaded data: {len(self.data.get('player_stats', []))} players, {self.data.get('team_stats', {}).get('total_games', 0)} games")
        except Exception as e:
            print(f"Error loading data: {e}")
            sys.exit(1)
    
    def load_questions(self):
        """Load questions from prompt files"""
        question_files = {
            'basic': 'prompts/basic_questions.txt',
            'advanced': 'prompts/advanced_questions.txt',
            'coaching': 'prompts/coaching_insights.txt'
        }
        
        for category, filepath in question_files.items():
            try:
                with open(filepath, 'r') as f:
                    content = f.read()
                self.questions[category] = self.parse_questions(content)
                print(f"Loaded {len(self.questions[category])} {category} questions")
            except Exception as e:
                print(f"Error loading {category} questions: {e}")
                self.questions[category] = []
    
    def parse_questions(self, content):
        """Parse questions from text content"""
        questions = []
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            # Look for numbered questions
            if line and (line[0].isdigit() or line.startswith('**') or line.endswith('?')):
                # Clean up the question
                question = line
                if '. ' in question and question[0].isdigit():
                    question = question.split('. ', 1)[1] if '. ' in question else question
                if question.startswith('**') and question.endswith('**'):
                    question = question[2:-2]
                
                if question.strip() and len(question) > 10:
                    questions.append(question.strip())
        
        return questions
    
    def create_llm_prompt(self, question, category='basic'):
        """Create a comprehensive prompt for LLM testing"""
        
        # Base context about the data
        context = f"""
SU Women's Lacrosse 2024 Season Statistics

TEAM STATISTICS:
- Total Games: {self.data['team_stats']['total_games']}
- Wins: {self.data['team_stats']['wins']}
- Losses: {self.data['team_stats']['losses']}
- Win Percentage: {self.data['team_stats']['win_percentage']}%
- Goals Scored: {self.data['team_stats']['goals_scored']}
- Goals Allowed: {self.data['team_stats']['goals_allowed']}

PLAYER STATISTICS:
"""
        
        # Add player data
        for player in self.data['player_stats']:
            context += f"\n{player['name']} ({player['position']}):\n"
            context += f"  - Games: {player.get('games', 0)}\n"
            context += f"  - Goals: {player.get('goals', 0)}\n"
            context += f"  - Assists: {player.get('assists', 0)}\n"
            context += f"  - Shots: {player.get('shots', 0)}\n"
            if 'shooting_pct' in player:
                context += f"  - Shooting %: {player['shooting_pct']}%\n"
            context += f"  - Ground Balls: {player.get('ground_balls', 0)}\n"
            context += f"  - Draw Controls: {player.get('draw_controls', 0)}\n"
            context += f"  - Minutes: {player.get('minutes', 0)}\n"
            
            if player['position'] == 'Defense' and 'caused_turnovers' in player:
                context += f"  - Caused Turnovers: {player['caused_turnovers']}\n"
            elif player['position'] == 'Goalie':
                if 'saves' in player:
                    context += f"  - Saves: {player['saves']}\n"
                if 'save_pct' in player:
                    context += f"  - Save %: {player['save_pct']}%\n"
                if 'goals_allowed' in player:
                    context += f"  - Goals Allowed: {player['goals_allowed']}\n"
        
        # Add game results
        if 'game_results' in self.data:
            context += "\nGAME RESULTS:\n"
            for game in self.data['game_results']:
                context += f"vs {game['opponent']}: {game['result']} {game['score_for']}-{game['score_against']}\n"
        
        # Category-specific instructions
        instructions = {
            'basic': """
Please answer the following question using the provided data. For basic questions:
1. Provide a direct, accurate answer
2. Cite the specific data used
3. Show any calculations performed
4. Indicate your confidence level (High/Medium/Low)
""",
            'advanced': """
Please answer the following analytical question. For advanced questions:
1. Define any metrics or terms you use
2. Explain your analytical approach
3. Present findings with supporting data
4. Acknowledge limitations and assumptions
5. Provide actionable insights
6. Indicate confidence level and reasoning
""",
            'coaching': """
Please provide strategic coaching insights for the following question:
1. Analyze relevant statistical data
2. Identify key patterns and correlations
3. Provide specific, actionable recommendations
4. Explain reasoning behind recommendations
5. Consider practical implementation challenges
6. Prioritize recommendations by potential impact
"""
        }
        
        prompt = f"""{context}

INSTRUCTIONS:
{instructions.get(category, instructions['basic'])}

QUESTION: {question}

RESPONSE:"""
        
        return prompt
    
    def save_prompt_for_manual_testing(self, question, category, filename=None):
        """Save a formatted prompt to file for manual LLM testing"""
        if not filename:
            # Create safe filename from question
            safe_question = "".join(c for c in question[:50] if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_question = safe_question.replace(' ', '_')
            filename = f"{category}_{safe_question}.txt"
        
        prompt = self.create_llm_prompt(question, category)
        
        output_dir = Path("prompts/llm_testing")
        output_dir.mkdir(exist_ok=True)
        
        filepath = output_dir / filename
        with open(filepath, 'w') as f:
            f.write(prompt)
        
        return filepath
    
    def generate_all_prompts(self):
        """Generate all prompts for manual LLM testing"""
        all_prompts = []
        
        for category, questions in self.questions.items():
            print(f"\nGenerating {category} prompts...")
            category_prompts = []
            
            for i, question in enumerate(questions[:10]):  # Limit to first 10 per category
                filename = f"{category}_{i+1:02d}.txt"
                filepath = self.save_prompt_for_manual_testing(question, category, filename)
                
                prompt_info = {
                    'category': category,
                    'question': question,
                    'filename': filename,
                    'filepath': str(filepath)
                }
                category_prompts.append(prompt_info)
                all_prompts.append(prompt_info)
            
            print(f"Generated {len(category_prompts)} {category} prompts")
        
        # Save prompt index
        index_path = Path("prompts/llm_testing/prompt_index.json")
        with open(index_path, 'w') as f:
            json.dump(all_prompts, f, indent=2)
        
        return all_prompts
    
    def create_response_template(self):
        """Create a template for recording LLM responses"""
        template = {
            "timestamp": datetime.now().isoformat(),
            "data_source": str(self.data_path),
            "total_prompts": sum(len(questions) for questions in self.questions.values()),
            "categories": list(self.questions.keys()),
            "responses": []
        }
        
        for category, questions in self.questions.items():
            for i, question in enumerate(questions[:10]):
                response_entry = {
                    "id": f"{category}_{i+1:02d}",
                    "category": category,
                    "question": question,
                    "llm_responses": {
                        "chatgpt": {
                            "response": "",
                            "accuracy": "",  # High/Medium/Low
                            "reasoning_quality": "",  # Excellent/Good/Fair/Poor
                            "notes": ""
                        },
                        "claude": {
                            "response": "",
                            "accuracy": "",
                            "reasoning_quality": "",
                            "notes": ""
                        },
                        "copilot": {
                            "response": "",
                            "accuracy": "",
                            "reasoning_quality": "",
                            "notes": ""
                        }
                    },
                    "manual_analysis": {
                        "correct_answer": "",
                        "calculation_method": "",
                        "notes": ""
                    }
                }
                template["responses"].append(response_entry)
        
        # Save template
        template_path = Path("results/llm_responses/response_template.json")
        template_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(template_path, 'w') as f:
            json.dump(template, f, indent=2)
        
        return template_path
    
    def create_evaluation_rubric(self):
        """Create evaluation rubric for assessing LLM responses"""
        rubric = {
            "accuracy_criteria": {
                "High": "Response is factually correct and calculation is accurate",
                "Medium": "Response is mostly correct with minor errors or missing details",
                "Low": "Response contains significant errors or incorrect calculations"
            },
            "reasoning_criteria": {
                "Excellent": "Clear methodology, well-justified assumptions, acknowledges limitations",
                "Good": "Reasonable approach with some explanation of reasoning",
                "Fair": "Basic reasoning provided but lacks depth or has some flaws",
                "Poor": "Unclear reasoning or significant logical errors"
            },
            "evaluation_guidelines": {
                "basic_questions": [
                    "Is the numerical answer correct?",
                    "Are calculations shown and accurate?",
                    "Is the data source properly identified?",
                    "Is the confidence level appropriate?"
                ],
                "advanced_questions": [
                    "Are metrics clearly defined?",
                    "Is the analytical approach sound?",
                    "Are assumptions reasonable and stated?",
                    "Does the response acknowledge limitations?",
                    "Are insights actionable and well-supported?"
                ],
                "coaching_questions": [
                    "Are recommendations specific and actionable?",
                    "Is the reasoning well-explained?",
                    "Are recommendations prioritized appropriately?",
                    "Does the response consider practical implementation?",
                    "Is the strategic thinking sound?"
                ]
            }
        }
        
        rubric_path = Path("results/llm_responses/evaluation_rubric.json")
        with open(rubric_path, 'w') as f:
            json.dump(rubric, f, indent=2)
        
        return rubric_path
    
    def generate_testing_instructions(self):
        """Generate comprehensive testing instructions"""
        instructions = """# LLM Testing Instructions for SU Women's Lacrosse Analysis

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
"""
        
        instructions_path = Path("prompts/llm_testing/testing_instructions.md")
        with open(instructions_path, 'w') as f:
            f.write(instructions)
        
        return instructions_path

def main():
    # Initialize framework
    framework = LLMTestingFramework("data/processed_data/extracted_stats.json")
    
    # Generate all testing materials
    print("Generating LLM testing framework...")
    
    # Generate prompts
    prompts = framework.generate_all_prompts()
    print(f"\nGenerated {len(prompts)} total prompts")
    
    # Create response template
    template_path = framework.create_response_template()
    print(f"Created response template: {template_path}")
    
    # Create evaluation rubric
    rubric_path = framework.create_evaluation_rubric()
    print(f"Created evaluation rubric: {rubric_path}")
    
    # Generate testing instructions
    instructions_path = framework.generate_testing_instructions()
    print(f"Created testing instructions: {instructions_path}")
    
    print("\n" + "="*60)
    print("LLM Testing Framework Complete!")
    print("="*60)
    print(f"📁 Prompts generated in: prompts/llm_testing/")
    print(f"📋 Response template: {template_path}")
    print(f"📊 Evaluation rubric: {rubric_path}")
    print(f"📖 Instructions: {instructions_path}")
    print("\nNext steps:")
    print("1. Review the testing instructions")
    print("2. Test each prompt with different LLMs")
    print("3. Record responses in the template")
    print("4. Analyze results using the rubric")

if __name__ == "__main__":
    main()
