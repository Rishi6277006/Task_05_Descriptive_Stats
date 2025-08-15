#!/usr/bin/env python3
"""
Statistics Generator for SU Women's Lacrosse Data
Generates basic statistical analysis for validation against LLM responses
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path

class WLaxStatsGenerator:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.data = None
        self.stats_summary = {}
        
    def load_data(self):
        """Load extracted data from JSON file"""
        try:
            with open(self.data_path, 'r') as f:
                self.data = json.load(f)
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def generate_basic_stats(self):
        """Generate basic statistical summaries"""
        if not self.data:
            print("No data loaded. Please load data first.")
            return
            
        # Team statistics
        team_stats = self.data.get('team_stats', {})
        self.stats_summary['team'] = {
            'total_games': team_stats.get('total_games', 'Unknown'),
            'wins': team_stats.get('wins', 'Unknown'),
            'losses': team_stats.get('losses', 'Unknown'),
            'win_percentage': self._calculate_win_percentage(team_stats)
        }
        
        # Player statistics
        players = self.data.get('player_stats', [])
        if players:
            self.stats_summary['players'] = {
                'total_players': len(players),
                'top_scorers': self._find_top_scorers(players),
                'most_efficient': self._find_most_efficient_players(players),
                'key_contributors': self._identify_key_contributors(players)
            }
    
    def _calculate_win_percentage(self, team_stats):
        """Calculate team win percentage"""
        wins = team_stats.get('wins', 0)
        losses = team_stats.get('losses', 0)
        total = wins + losses
        
        if total > 0:
            return round((wins / total) * 100, 2)
        return 0
    
    def _find_top_scorers(self, players):
        """Find players with highest goal counts"""
        # This would need to be customized based on actual data structure
        return sorted(players, key=lambda x: x.get('goals', 0), reverse=True)[:5]
    
    def _find_most_efficient_players(self, players):
        """Find most efficient players (goals per game/minute)"""
        # This would need to be customized based on actual data structure
        return sorted(players, key=lambda x: x.get('efficiency', 0), reverse=True)[:5]
    
    def _identify_key_contributors(self, players):
        """Identify key contributors based on multiple metrics"""
        # This would need to be customized based on actual data structure
        return players[:10]  # Placeholder
    
    def generate_advanced_analysis(self):
        """Generate advanced statistical analysis"""
        if not self.data:
            return
            
        players = self.data.get('player_stats', [])
        
        # Calculate improvement metrics (would need historical data)
        self.stats_summary['advanced'] = {
            'most_improved': self._identify_most_improved(players),
            'impact_players': self._identify_impact_players(players),
            'efficiency_analysis': self._analyze_efficiency(players),
            'team_strengths': self._analyze_team_strengths(),
            'areas_for_improvement': self._identify_improvement_areas()
        }
    
    def _identify_most_improved(self, players):
        """Identify most improved players (placeholder)"""
        return "Analysis requires historical data comparison"
    
    def _identify_impact_players(self, players):
        """Identify players with biggest impact on team success"""
        return "Analysis requires correlation with team performance"
    
    def _analyze_efficiency(self, players):
        """Analyze player efficiency metrics"""
        return "Efficiency analysis based on goals per minute/opportunity"
    
    def _analyze_team_strengths(self):
        """Analyze team strengths"""
        return "Team strength analysis based on statistical patterns"
    
    def _identify_improvement_areas(self):
        """Identify areas for team improvement"""
        return "Improvement areas based on statistical weaknesses"
    
    def save_statistics(self, output_path):
        """Save generated statistics to JSON file"""
        with open(output_path, 'w') as f:
            json.dump(self.stats_summary, f, indent=2)
    
    def generate_report(self):
        """Generate a comprehensive statistical report"""
        report = {
            'summary': self.stats_summary,
            'key_findings': self._generate_key_findings(),
            'recommendations': self._generate_recommendations()
        }
        return report
    
    def _generate_key_findings(self):
        """Generate key findings from the analysis"""
        findings = []
        
        if 'team' in self.stats_summary:
            team = self.stats_summary['team']
            findings.append(f"Team played {team['total_games']} games")
            findings.append(f"Win percentage: {team['win_percentage']}%")
        
        if 'players' in self.stats_summary:
            players = self.stats_summary['players']
            findings.append(f"Analyzed {players['total_players']} players")
        
        return findings
    
    def _generate_recommendations(self):
        """Generate recommendations based on analysis"""
        return [
            "Focus on improving shooting accuracy",
            "Develop defensive strategies",
            "Enhance player conditioning",
            "Implement data-driven training programs"
        ]

def main():
    # Initialize statistics generator
    generator = WLaxStatsGenerator("data/processed_data/extracted_stats.json")
    
    # Load data
    if not generator.load_data():
        print("Failed to load data. Please run data extraction first.")
        return
    
    # Generate statistics
    print("Generating basic statistics...")
    generator.generate_basic_stats()
    
    print("Generating advanced analysis...")
    generator.generate_advanced_analysis()
    
    # Save results
    output_path = "results/statistical_analysis/generated_stats.json"
    generator.save_statistics(output_path)
    
    # Generate report
    report = generator.generate_report()
    
    print("Statistics generation complete!")
    print(f"Results saved to {output_path}")
    print("\nKey Findings:")
    for finding in report['key_findings']:
        print(f"- {finding}")

if __name__ == "__main__":
    main() 