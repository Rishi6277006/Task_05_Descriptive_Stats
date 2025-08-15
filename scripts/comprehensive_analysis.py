#!/usr/bin/env python3
"""
Comprehensive Statistical Analysis for SU Women's Lacrosse
Generates detailed baseline statistics for LLM comparison
"""

import json
import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

class ComprehensiveAnalyzer:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.data = None
        self.analysis = {}
        self.load_data()
        
    def load_data(self):
        """Load the extracted data"""
        with open(self.data_path, 'r') as f:
            self.data = json.load(f)
        
        # Convert to DataFrame for easier analysis
        self.players_df = pd.DataFrame(self.data['player_stats'])
        self.games_df = pd.DataFrame(self.data['game_results'])
        
    def analyze_basic_stats(self):
        """Generate basic statistical analysis"""
        team_stats = self.data['team_stats']
        
        basic_analysis = {
            "team_overview": {
                "total_games": team_stats['total_games'],
                "wins": team_stats['wins'],
                "losses": team_stats['losses'],
                "win_percentage": team_stats['win_percentage'],
                "goals_per_game": round(team_stats['goals_scored'] / team_stats['total_games'], 2),
                "goals_allowed_per_game": round(team_stats['goals_allowed'] / team_stats['total_games'], 2),
                "goal_differential": team_stats['goals_scored'] - team_stats['goals_allowed']
            },
            "top_performers": {
                "leading_scorer": self.players_df.loc[self.players_df['goals'].idxmax()],
                "most_assists": self.players_df.loc[self.players_df['assists'].idxmax()],
                "most_minutes": self.players_df.loc[self.players_df['minutes'].idxmax()],
                "best_shooting_pct": self.players_df[self.players_df['shots'] >= 10].loc[
                    self.players_df[self.players_df['shots'] >= 10]['shooting_pct'].idxmax()
                ] if len(self.players_df[self.players_df['shots'] >= 10]) > 0 else None
            },
            "team_totals": {
                "total_goals": int(self.players_df['goals'].sum()),
                "total_assists": int(self.players_df['assists'].sum()),
                "total_shots": int(self.players_df['shots'].sum()),
                "team_shooting_pct": round((self.players_df['goals'].sum() / self.players_df['shots'].sum()) * 100, 2)
            }
        }
        
        self.analysis['basic'] = basic_analysis
        return basic_analysis
    
    def analyze_player_efficiency(self):
        """Analyze player efficiency metrics"""
        # Calculate efficiency metrics
        self.players_df['goals_per_minute'] = self.players_df['goals'] / self.players_df['minutes']
        self.players_df['points'] = self.players_df['goals'] + self.players_df['assists']
        self.players_df['points_per_minute'] = self.players_df['points'] / self.players_df['minutes']
        self.players_df['shots_per_minute'] = self.players_df['shots'] / self.players_df['minutes']
        
        efficiency_analysis = {
            "most_efficient_scorer": self.players_df.loc[self.players_df['goals_per_minute'].idxmax()],
            "most_productive_player": self.players_df.loc[self.players_df['points_per_minute'].idxmax()],
            "efficiency_rankings": self.players_df.nlargest(5, 'points_per_minute')[
                ['name', 'position', 'points', 'minutes', 'points_per_minute']
            ].to_dict('records'),
            "position_analysis": self.players_df.groupby('position').agg({
                'goals': 'mean',
                'assists': 'mean',
                'points': 'mean',
                'minutes': 'mean',
                'points_per_minute': 'mean'
            }).round(2).to_dict()
        }
        
        self.analysis['efficiency'] = efficiency_analysis
        return efficiency_analysis
    
    def identify_most_improved_player(self):
        """Identify most improved player based on available metrics"""
        # Since we don't have historical data, we'll use a composite metric
        # based on efficiency, consistency, and contribution
        
        # Normalize key metrics
        metrics = ['goals', 'assists', 'points_per_minute', 'shooting_pct']
        for metric in metrics:
            if metric in self.players_df.columns:
                self.players_df[f'{metric}_normalized'] = (
                    self.players_df[metric] - self.players_df[metric].min()
                ) / (self.players_df[metric].max() - self.players_df[metric].min())
        
        # Create composite improvement score (hypothetical)
        improvement_factors = ['goals_normalized', 'assists_normalized', 'points_per_minute_normalized']
        self.players_df['improvement_score'] = self.players_df[improvement_factors].mean(axis=1)
        
        most_improved = self.players_df.loc[self.players_df['improvement_score'].idxmax()]
        
        improvement_analysis = {
            "most_improved_player": {
                "name": most_improved['name'],
                "position": most_improved['position'],
                "improvement_score": round(most_improved['improvement_score'], 3),
                "reasoning": "Based on composite score of goals, assists, and efficiency metrics",
                "key_strengths": self._identify_player_strengths(most_improved)
            },
            "improvement_rankings": self.players_df.nlargest(5, 'improvement_score')[
                ['name', 'position', 'improvement_score']
            ].to_dict('records')
        }
        
        self.analysis['improvement'] = improvement_analysis
        return improvement_analysis
    
    def _identify_player_strengths(self, player):
        """Identify a player's key strengths"""
        strengths = []
        
        if player['goals'] >= self.players_df['goals'].quantile(0.75):
            strengths.append("High goal scoring")
        if player['assists'] >= self.players_df['assists'].quantile(0.75):
            strengths.append("Strong playmaking")
        if player.get('shooting_pct', 0) >= self.players_df['shooting_pct'].quantile(0.75):
            strengths.append("Excellent shooting accuracy")
        if player['minutes'] >= self.players_df['minutes'].quantile(0.75):
            strengths.append("High playing time/durability")
        
        return strengths if strengths else ["Consistent contributor"]
    
    def analyze_team_strategy(self):
        """Analyze team strengths and strategic recommendations"""
        
        # Offensive analysis
        total_goals = self.players_df['goals'].sum()
        attack_goals = self.players_df[self.players_df['position'] == 'Attack']['goals'].sum()
        midfield_goals = self.players_df[self.players_df['position'] == 'Midfield']['goals'].sum()
        
        # Defensive analysis
        defense_stats = self.players_df[self.players_df['position'] == 'Defense']
        
        strategy_analysis = {
            "offensive_profile": {
                "total_goals": int(total_goals),
                "attack_contribution": round((attack_goals / total_goals) * 100, 1),
                "midfield_contribution": round((midfield_goals / total_goals) * 100, 1),
                "balanced_scoring": len(self.players_df[self.players_df['goals'] >= 5]),
                "primary_scorers": self.players_df[self.players_df['goals'] >= 15]['name'].tolist()
            },
            "team_strengths": self._identify_team_strengths(),
            "areas_for_improvement": self._identify_improvement_areas(),
            "win_factors": self._analyze_win_factors()
        }
        
        self.analysis['strategy'] = strategy_analysis
        return strategy_analysis
    
    def _identify_team_strengths(self):
        """Identify team's statistical strengths"""
        strengths = []
        
        team_shooting = (self.players_df['goals'].sum() / self.players_df['shots'].sum()) * 100
        if team_shooting > 30:
            strengths.append(f"Strong shooting accuracy ({team_shooting:.1f}%)")
        
        if self.players_df['assists'].sum() / self.players_df['goals'].sum() > 0.6:
            strengths.append("Good ball movement and teamwork")
        
        if len(self.players_df[self.players_df['goals'] >= 10]) >= 4:
            strengths.append("Balanced scoring across multiple players")
        
        return strengths if strengths else ["Developing team with growth potential"]
    
    def _identify_improvement_areas(self):
        """Identify areas where team could improve"""
        improvements = []
        
        win_pct = self.data['team_stats']['win_percentage']
        if win_pct < 60:
            improvements.append("Overall consistency and game management")
        
        goals_per_game = self.data['team_stats']['goals_scored'] / self.data['team_stats']['total_games']
        if goals_per_game < 12:
            improvements.append("Offensive efficiency and scoring production")
        
        goals_allowed = self.data['team_stats']['goals_allowed'] / self.data['team_stats']['total_games']
        if goals_allowed > 10:
            improvements.append("Defensive consistency and goal prevention")
        
        return improvements
    
    def _analyze_win_factors(self):
        """Analyze factors that correlate with wins"""
        # Simplified analysis based on available data
        avg_goals_for = self.data['team_stats']['goals_scored'] / self.data['team_stats']['total_games']
        avg_goals_against = self.data['team_stats']['goals_allowed'] / self.data['team_stats']['total_games']
        
        win_factors = {
            "offensive_threshold": f"Score {avg_goals_for + 2:.0f}+ goals per game",
            "defensive_threshold": f"Allow fewer than {avg_goals_against - 1:.0f} goals per game",
            "key_player_performance": "Top 3 scorers need to maintain current production",
            "depth_factor": "Bench players contributing 20%+ of total scoring"
        }
        
        return win_factors
    
    def coaching_recommendations(self):
        """Generate specific coaching recommendations"""
        
        # Analyze the primary research question
        offense_focus = self._should_focus_on_offense()
        key_player = self._identify_game_changer()
        
        recommendations = {
            "primary_question_analysis": {
                "focus_area": "offense" if offense_focus else "defense",
                "reasoning": self._get_focus_reasoning(offense_focus),
                "key_player_to_develop": key_player,
                "development_plan": self._create_development_plan(key_player),
                "expected_impact": "Could result in 2-3 additional wins through improved efficiency"
            },
            "specific_recommendations": [
                {
                    "area": "Offensive Development",
                    "action": f"Work with {key_player['name']} on shot selection and efficiency",
                    "priority": "High",
                    "timeline": "Immediate - next 4 weeks"
                },
                {
                    "area": "Team Chemistry",
                    "action": "Increase passing combinations between top scorers",
                    "priority": "Medium",
                    "timeline": "Ongoing throughout season"
                },
                {
                    "area": "Game Management",
                    "action": "Develop strategies for maintaining leads",
                    "priority": "High",
                    "timeline": "Before next competitive game"
                }
            ]
        }
        
        self.analysis['coaching'] = recommendations
        return recommendations
    
    def _should_focus_on_offense(self):
        """Determine if team should focus on offense or defense"""
        goals_per_game = self.data['team_stats']['goals_scored'] / self.data['team_stats']['total_games']
        goals_allowed_per_game = self.data['team_stats']['goals_allowed'] / self.data['team_stats']['total_games']
        
        # Compare to typical D1 women's lacrosse averages (approximately 12-13 goals per game)
        offensive_efficiency = goals_per_game / 12.0
        defensive_efficiency = 12.0 / goals_allowed_per_game
        
        return offensive_efficiency < defensive_efficiency
    
    def _get_focus_reasoning(self, offense_focus):
        """Provide reasoning for offensive vs defensive focus"""
        if offense_focus:
            return "Team allows fewer goals per game relative to scoring, indicating stronger defensive performance"
        else:
            return "Team scores well but allows too many goals, indicating defensive improvements needed"
    
    def _identify_game_changer(self):
        """Identify the player with highest potential impact"""
        # Look for player with good stats but room for improvement
        candidates = self.players_df[
            (self.players_df['minutes'] >= 400) &  # Regular playing time
            (self.players_df['shots'] >= 20)  # Active shooter
        ].copy()
        
        if len(candidates) == 0:
            candidates = self.players_df.copy()
        
        # Score based on potential impact
        candidates['impact_score'] = (
            candidates['minutes'] * 0.3 +  # Playing time
            candidates['shots'] * 0.4 +   # Shot volume
            (100 - candidates['shooting_pct']) * 0.3  # Room for improvement
        )
        
        game_changer = candidates.loc[candidates['impact_score'].idxmax()]
        
        return {
            "name": game_changer['name'],
            "position": game_changer['position'],
            "current_stats": {
                "goals": int(game_changer['goals']),
                "shooting_pct": game_changer['shooting_pct'],
                "minutes": int(game_changer['minutes'])
            },
            "improvement_potential": f"Could improve shooting by 5-10% with focused training"
        }
    
    def _create_development_plan(self, player):
        """Create specific development plan for key player"""
        return [
            f"Individual shooting practice - 30 minutes daily",
            f"Film study of shooting mechanics and decision-making",
            f"Scrimmage scenarios focusing on high-percentage shots",
            f"Mental preparation and confidence building exercises"
        ]
    
    def save_analysis(self, output_path):
        """Save comprehensive analysis to file"""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(self.analysis, f, indent=2, default=str)
        
        print(f"Comprehensive analysis saved to {output_path}")
    
    def generate_summary_report(self):
        """Generate a summary report of all findings"""
        report = f"""
# SU Women's Lacrosse 2024 Season Analysis Report

## Team Overview
- **Record**: {self.analysis['basic']['team_overview']['wins']}-{self.analysis['basic']['team_overview']['losses']} ({self.analysis['basic']['team_overview']['win_percentage']}%)
- **Goals Per Game**: {self.analysis['basic']['team_overview']['goals_per_game']}
- **Goals Allowed Per Game**: {self.analysis['basic']['team_overview']['goals_allowed_per_game']}
- **Goal Differential**: {self.analysis['basic']['team_overview']['goal_differential']}

## Top Performers
- **Leading Scorer**: {self.analysis['basic']['top_performers']['leading_scorer']['name']} ({self.analysis['basic']['top_performers']['leading_scorer']['goals']} goals)
- **Most Assists**: {self.analysis['basic']['top_performers']['most_assists']['name']} ({self.analysis['basic']['top_performers']['most_assists']['assists']} assists)
- **Most Efficient**: {self.analysis['efficiency']['most_productive_player']['name']} ({self.analysis['efficiency']['most_productive_player']['points_per_minute']:.4f} points/min)

## Strategic Recommendations
**Primary Focus**: {self.analysis['coaching']['primary_question_analysis']['focus_area'].title()}
**Key Player Development**: {self.analysis['coaching']['primary_question_analysis']['key_player_to_develop']['name']}

### Reasoning
{self.analysis['coaching']['primary_question_analysis']['reasoning']}

### Development Plan
{chr(10).join(f"- {item}" for item in self.analysis['coaching']['primary_question_analysis']['development_plan'])}

## Expected Impact
{self.analysis['coaching']['primary_question_analysis']['expected_impact']}
"""
        
        return report

def main():
    # Initialize analyzer
    analyzer = ComprehensiveAnalyzer("data/processed_data/extracted_stats.json")
    
    # Run all analyses
    print("Generating comprehensive statistical analysis...")
    
    analyzer.analyze_basic_stats()
    print("✓ Basic statistics analysis complete")
    
    analyzer.analyze_player_efficiency()
    print("✓ Player efficiency analysis complete")
    
    analyzer.identify_most_improved_player()
    print("✓ Most improved player analysis complete")
    
    analyzer.analyze_team_strategy()
    print("✓ Team strategy analysis complete")
    
    analyzer.coaching_recommendations()
    print("✓ Coaching recommendations complete")
    
    # Save results
    output_path = "results/statistical_analysis/comprehensive_analysis.json"
    analyzer.save_analysis(output_path)
    
    # Generate summary report
    report = analyzer.generate_summary_report()
    report_path = Path("results/statistical_analysis/analysis_summary.md")
    with open(report_path, 'w') as f:
        f.write(report)
    
    print(f"\n📊 Analysis complete!")
    print(f"📁 Detailed results: {output_path}")
    print(f"📋 Summary report: {report_path}")
    
    # Print key findings
    print("\n" + "="*60)
    print("KEY FINDINGS")
    print("="*60)
    print(report)

if __name__ == "__main__":
    main()
