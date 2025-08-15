#!/usr/bin/env python3
"""
Data Extractor for SU Women's Lacrosse Statistics
Extracts structured data from PDF files for LLM analysis
"""

import PyPDF2
import pandas as pd
import re
import json
from pathlib import Path

class WLaxDataExtractor:
    def __init__(self, pdf_path):
        self.pdf_path = Path(pdf_path)
        self.raw_text = ""
        self.extracted_data = {}
        
    def extract_text_from_pdf(self):
        """Extract text content from PDF file"""
        try:
            with open(self.pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text()
                self.raw_text = text
                return text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return None
    
    def parse_player_stats(self):
        """Parse player statistics from extracted text"""
        # This is a simplified parser - would need refinement based on actual PDF structure
        players = []
        
        # Look for patterns that might indicate player data
        lines = self.raw_text.split('\n')
        current_player = {}
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Look for player name patterns (capitalized names)
            if re.match(r'^[A-Z][a-z]+ [A-Z][a-z]+$', line):
                if current_player:
                    players.append(current_player)
                current_player = {'name': line}
                
            # Look for statistical patterns
            elif re.search(r'\d+', line):
                # Extract numbers that might be stats
                numbers = re.findall(r'\d+', line)
                if len(numbers) >= 2:
                    current_player['stats'] = numbers
                    
        if current_player:
            players.append(current_player)
            
        return players
    
    def extract_team_stats(self):
        """Extract team-level statistics"""
        team_stats = {
            'total_games': 0,
            'wins': 0,
            'losses': 0,
            'goals_scored': 0,
            'goals_allowed': 0
        }
        
        # Parse team statistics from text
        # This would need to be customized based on actual PDF format
        
        return team_stats
    
    def save_extracted_data(self, output_path):
        """Save extracted data to JSON file"""
        data = {
            'team_stats': self.extracted_data.get('team_stats', {}),
            'player_stats': self.extracted_data.get('player_stats', []),
            'raw_text': self.raw_text[:1000] + "..." if len(self.raw_text) > 1000 else self.raw_text
        }
        
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)
            
    def extract_all_data(self):
        """Main extraction method"""
        print("Extracting text from PDF...")
        self.extract_text_from_pdf()
        
        print("Parsing player statistics...")
        players = self.parse_player_stats()
        
        print("Extracting team statistics...")
        team_stats = self.extract_team_stats()
        
        self.extracted_data = {
            'team_stats': team_stats,
            'player_stats': players
        }
        
        return self.extracted_data

def main():
    # Initialize extractor
    extractor = WLaxDataExtractor("data/2024_SU_WLAX_Stats.pdf")
    
    # Extract all data
    data = extractor.extract_all_data()
    
    # Save to processed data directory
    output_path = "data/processed_data/extracted_stats.json"
    extractor.save_extracted_data(output_path)
    
    print(f"Data extraction complete. Results saved to {output_path}")
    print(f"Found {len(data['player_stats'])} players")
    print(f"Team stats: {data['team_stats']}")

if __name__ == "__main__":
    main() 