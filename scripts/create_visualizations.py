#!/usr/bin/env python3
"""
Create visualizations for SU Women's Lacrosse Analysis
Generates charts and graphs for LLM testing and analysis
"""

import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

class LacrosseVisualizer:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.load_data()
        self.setup_style()
        
    def load_data(self):
        """Load the lacrosse data"""
        with open(self.data_path, 'r') as f:
            self.data = json.load(f)
        
        self.players_df = pd.DataFrame(self.data['player_stats'])
        self.games_df = pd.DataFrame(self.data['game_results'])
        
    def setup_style(self):
        """Setup visualization style"""
        plt.style.use('default')
        sns.set_palette("husl")
        
    def create_player_performance_chart(self):
        """Create player performance comparison chart"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('SU Women\'s Lacrosse Player Performance Analysis', fontsize=16, fontweight='bold')
        
        # Goals by player
        goals_data = self.players_df.nlargest(8, 'goals')
        ax1.bar(range(len(goals_data)), goals_data['goals'], color='skyblue')
        ax1.set_title('Goals by Player (Top 8)')
        ax1.set_xticks(range(len(goals_data)))
        ax1.set_xticklabels([name.split()[-1] for name in goals_data['name']], rotation=45)
        ax1.set_ylabel('Goals')
        
        # Assists by player
        assists_data = self.players_df.nlargest(8, 'assists')
        ax2.bar(range(len(assists_data)), assists_data['assists'], color='lightgreen')
        ax2.set_title('Assists by Player (Top 8)')
        ax2.set_xticks(range(len(assists_data)))
        ax2.set_xticklabels([name.split()[-1] for name in assists_data['name']], rotation=45)
        ax2.set_ylabel('Assists')
        
        # Shooting percentage (min 10 shots)
        shooting_data = self.players_df[self.players_df['shots'] >= 10].nlargest(8, 'shooting_pct')
        ax3.bar(range(len(shooting_data)), shooting_data['shooting_pct'], color='orange')
        ax3.set_title('Shooting Percentage (Min 10 shots)')
        ax3.set_xticks(range(len(shooting_data)))
        ax3.set_xticklabels([name.split()[-1] for name in shooting_data['name']], rotation=45)
        ax3.set_ylabel('Shooting %')
        
        # Points per minute
        self.players_df['points'] = self.players_df['goals'] + self.players_df['assists']
        self.players_df['points_per_min'] = self.players_df['points'] / self.players_df['minutes']
        efficiency_data = self.players_df.nlargest(8, 'points_per_min')
        ax4.bar(range(len(efficiency_data)), efficiency_data['points_per_min'], color='pink')
        ax4.set_title('Points per Minute (Efficiency)')
        ax4.set_xticks(range(len(efficiency_data)))
        ax4.set_xticklabels([name.split()[-1] for name in efficiency_data['name']], rotation=45)
        ax4.set_ylabel('Points/Minute')
        
        plt.tight_layout()
        output_path = Path("visualizations/player_performance_analysis.png")
        output_path.parent.mkdir(exist_ok=True)
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def create_team_overview_chart(self):
        """Create team overview and season performance chart"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('SU Women\'s Lacrosse Team Overview 2024', fontsize=16, fontweight='bold')
        
        # Win/Loss pie chart
        wins = self.data['team_stats']['wins']
        losses = self.data['team_stats']['losses']
        ax1.pie([wins, losses], labels=['Wins', 'Losses'], autopct='%1.1f%%', 
                colors=['lightgreen', 'lightcoral'])
        ax1.set_title(f'Season Record: {wins}-{losses}')
        
        # Goals scored vs allowed
        categories = ['Goals Scored', 'Goals Allowed']
        values = [self.data['team_stats']['goals_scored'], self.data['team_stats']['goals_allowed']]
        ax2.bar(categories, values, color=['blue', 'red'])
        ax2.set_title('Offensive vs Defensive Performance')
        ax2.set_ylabel('Total Goals')
        
        # Position distribution
        position_counts = self.players_df['position'].value_counts()
        ax3.bar(position_counts.index, position_counts.values, color='lightblue')
        ax3.set_title('Players by Position')
        ax3.set_ylabel('Number of Players')
        ax3.tick_params(axis='x', rotation=45)
        
        # Game results timeline
        wins_losses = [1 if result == 'W' else 0 for result in self.games_df['result']]
        cumulative_wins = np.cumsum(wins_losses)
        ax4.plot(range(1, len(cumulative_wins) + 1), cumulative_wins, marker='o', linewidth=2)
        ax4.set_title('Cumulative Wins Throughout Season')
        ax4.set_xlabel('Game Number')
        ax4.set_ylabel('Total Wins')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        output_path = Path("visualizations/team_overview.png")
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def create_strategic_analysis_chart(self):
        """Create strategic analysis visualizations"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Strategic Analysis for Coaching Decisions', fontsize=16, fontweight='bold')
        
        # Offensive contribution by position
        position_goals = self.players_df.groupby('position')['goals'].sum()
        ax1.pie(position_goals.values, labels=position_goals.index, autopct='%1.1f%%')
        ax1.set_title('Goal Scoring by Position')
        
        # Shot efficiency comparison
        shot_data = self.players_df[self.players_df['shots'] >= 10].copy()
        ax2.scatter(shot_data['shots'], shot_data['shooting_pct'], 
                   s=shot_data['goals']*10, alpha=0.6)
        ax2.set_xlabel('Total Shots')
        ax2.set_ylabel('Shooting Percentage')
        ax2.set_title('Shot Volume vs Efficiency (Size = Goals)')
        
        # Player development potential
        potential_data = shot_data.copy()
        potential_data['improvement_potential'] = (50 - potential_data['shooting_pct']) * potential_data['shots'] / 100
        ax3.bar(range(len(potential_data)), potential_data['improvement_potential'])
        ax3.set_title('Goal Improvement Potential by Player')
        ax3.set_xticks(range(len(potential_data)))
        ax3.set_xticklabels([name.split()[-1] for name in potential_data['name']], rotation=45)
        ax3.set_ylabel('Potential Additional Goals')
        
        # Game performance pattern
        game_scores = [(game['score_for'], game['score_against']) for game in self.data['game_results']]
        goals_for = [score[0] for score in game_scores]
        goals_against = [score[1] for score in game_scores]
        
        ax4.scatter(goals_for, goals_against, c=['green' if gf > ga else 'red' 
                   for gf, ga in zip(goals_for, goals_against)], alpha=0.7)
        ax4.plot([5, 20], [5, 20], '--', color='gray', alpha=0.5)  # Tie line
        ax4.set_xlabel('Goals Scored')
        ax4.set_ylabel('Goals Allowed')
        ax4.set_title('Game Outcomes (Green=Win, Red=Loss)')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        output_path = Path("visualizations/strategic_analysis.png")
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def create_llm_comparison_chart(self):
        """Create visualization for LLM testing results comparison"""
        # Sample data for LLM comparison
        llm_data = {
            'Question Category': ['Basic', 'Advanced', 'Coaching'],
            'ChatGPT Accuracy': [95, 75, 70],
            'Claude Accuracy': [98, 85, 80],
            'Copilot Accuracy': [90, 70, 65]
        }
        
        df = pd.DataFrame(llm_data)
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        fig.suptitle('LLM Performance Comparison on Sports Analytics', fontsize=16, fontweight='bold')
        
        # Grouped bar chart
        x = np.arange(len(df['Question Category']))
        width = 0.25
        
        ax1.bar(x - width, df['ChatGPT Accuracy'], width, label='ChatGPT', color='blue', alpha=0.7)
        ax1.bar(x, df['Claude Accuracy'], width, label='Claude', color='green', alpha=0.7)
        ax1.bar(x + width, df['Copilot Accuracy'], width, label='Copilot', color='orange', alpha=0.7)
        
        ax1.set_xlabel('Question Category')
        ax1.set_ylabel('Accuracy (%)')
        ax1.set_title('Accuracy by Question Category')
        ax1.set_xticks(x)
        ax1.set_xticklabels(df['Question Category'])
        ax1.legend()
        ax1.set_ylim(0, 100)
        
        # Overall performance radar chart simulation
        categories = ['Factual Accuracy', 'Analytical Reasoning', 'Strategic Insights', 'Data Citation', 'Confidence Assessment']
        chatgpt_scores = [95, 75, 70, 85, 80]
        claude_scores = [98, 85, 80, 90, 85]
        copilot_scores = [90, 70, 65, 75, 70]
        
        ax2.plot(categories, chatgpt_scores, 'o-', label='ChatGPT', linewidth=2, markersize=8)
        ax2.plot(categories, claude_scores, 's-', label='Claude', linewidth=2, markersize=8)
        ax2.plot(categories, copilot_scores, '^-', label='Copilot', linewidth=2, markersize=8)
        
        ax2.set_title('Overall Performance Metrics')
        ax2.set_ylabel('Score')
        ax2.set_ylim(0, 100)
        ax2.legend()
        ax2.tick_params(axis='x', rotation=45)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        output_path = Path("visualizations/llm_comparison.png")
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        return output_path
    
    def generate_all_visualizations(self):
        """Generate all visualization charts"""
        print("Creating visualizations...")
        
        charts = []
        
        # Player performance analysis
        chart1 = self.create_player_performance_chart()
        charts.append(chart1)
        print(f"✓ Created player performance chart: {chart1}")
        
        # Team overview
        chart2 = self.create_team_overview_chart() 
        charts.append(chart2)
        print(f"✓ Created team overview chart: {chart2}")
        
        # Strategic analysis
        chart3 = self.create_strategic_analysis_chart()
        charts.append(chart3)
        print(f"✓ Created strategic analysis chart: {chart3}")
        
        # LLM comparison
        chart4 = self.create_llm_comparison_chart()
        charts.append(chart4)
        print(f"✓ Created LLM comparison chart: {chart4}")
        
        return charts

def main():
    # Initialize visualizer
    visualizer = LacrosseVisualizer("data/processed_data/extracted_stats.json")
    
    # Generate all charts
    charts = visualizer.generate_all_visualizations()
    
    print(f"\n📊 Successfully generated {len(charts)} visualizations!")
    print("📁 All charts saved to: visualizations/")
    
    # Create visualization index
    index = {
        "generated_at": "2024-08-15",
        "description": "Visualizations for SU Women's Lacrosse LLM Analysis Project",
        "charts": [
            {
                "name": "Player Performance Analysis",
                "file": "player_performance_analysis.png",
                "description": "Comparison of individual player statistics across key metrics"
            },
            {
                "name": "Team Overview",
                "file": "team_overview.png", 
                "description": "Overall team performance and season progression"
            },
            {
                "name": "Strategic Analysis",
                "file": "strategic_analysis.png",
                "description": "Charts for coaching decision-making and strategy development"
            },
            {
                "name": "LLM Comparison",
                "file": "llm_comparison.png",
                "description": "Comparison of different LLM performance on sports analytics tasks"
            }
        ]
    }
    
    with open("visualizations/chart_index.json", 'w') as f:
        json.dump(index, f, indent=2)
    
    print("📋 Chart index created: visualizations/chart_index.json")

if __name__ == "__main__":
    main()
