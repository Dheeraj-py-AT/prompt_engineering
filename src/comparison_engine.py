"""
Comparison Engine Module
------------------------
Compares bad vs good prompts and generates insights
"""

import json
from src.prompt_analyzer import PromptAnalyzer


class ComparisonEngine:
    """Engine for comparing and analyzing prompt examples"""
    
    def __init__(self):
        """Initialize the comparison engine"""
        self.analyzer = PromptAnalyzer()
    
    def load_examples(self, filepath):
        """
        Load examples from JSON file
        
        Args:
            filepath (str): Path to JSON file
            
        Returns:
            dict: Loaded examples
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print(f"✓ Loaded examples from {filepath}")
            return data
        except FileNotFoundError:
            print(f"✗ File not found: {filepath}")
            return None
        except json.JSONDecodeError:
            print(f"✗ Invalid JSON in {filepath}")
            return None
    
    def analyze_all_examples(self, examples_data):
        """
        Analyze all examples and return comparison data
        
        Args:
            examples_data (dict): Dictionary containing examples
            
        Returns:
            list: List of analyzed examples with comparisons
        """
        if not examples_data or 'examples' not in examples_data:
            print("✗ No examples found in data")
            return []
        
        analyzed = []
        
        for example in examples_data['examples']:
            comparison = self.analyzer.compare_prompts(
                example['bad_prompt'],
                example['good_prompt']
            )
            
            # Add original example data
            comparison['task'] = example['task']
            comparison['id'] = example['id']
            comparison['bad_output'] = example['bad_output']
            comparison['good_output'] = example['good_output']
            comparison['improvement_note'] = example['improvement']
            
            analyzed.append(comparison)
        
        return analyzed
    
    def get_summary_statistics(self, analyzed_examples):
        """
        Calculate summary statistics across all examples
        
        Args:
            analyzed_examples (list): List of analyzed examples
            
        Returns:
            dict: Summary statistics
        """
        if not analyzed_examples:
            return {}
        
        # Initialize accumulators
        bad_scores = []
        good_scores = []
        improvements = []
        
        for example in analyzed_examples:
            bad_scores.append(example['bad_metrics']['overall_score'])
            good_scores.append(example['good_metrics']['overall_score'])
            improvements.append(example['improvements']['overall_score'])
        
        summary = {
            'total_examples': len(analyzed_examples),
            'avg_bad_score': round(sum(bad_scores) / len(bad_scores), 1),
            'avg_good_score': round(sum(good_scores) / len(good_scores), 1),
            'avg_improvement': round(sum(improvements) / len(improvements), 1),
            'tasks_covered': [ex['task'] for ex in analyzed_examples]
        }
        
        return summary
    
    def generate_comparison_report(self, analyzed_examples):
        """
        Generate a text report comparing all examples
        
        Args:
            analyzed_examples (list): List of analyzed examples
            
        Returns:
            str: Formatted report
        """
        report = []
        report.append("=" * 70)
        report.append("PROMPT ENGINEERING COMPARISON REPORT")
        report.append("=" * 70)
        report.append("")
        
        # Summary
        summary = self.get_summary_statistics(analyzed_examples)
        report.append("📊 SUMMARY STATISTICS:")
        report.append(f"  Total Examples: {summary['total_examples']}")
        report.append(f"  Average Bad Prompt Score: {summary['avg_bad_score']}/10")
        report.append(f"  Average Good Prompt Score: {summary['avg_good_score']}/10")
        report.append(f"  Average Improvement: {summary['avg_improvement']}%")
        report.append("")
        
        # Individual examples
        report.append("📋 DETAILED COMPARISONS:")
        report.append("")
        
        for i, example in enumerate(analyzed_examples, 1):
            report.append(f"{i}. {example['task'].upper()}")
            report.append("-" * 70)
            report.append(f"Bad Prompt: \"{example['bad_prompt']}\"")
            report.append(f"  Score: {example['bad_metrics']['overall_score']}/10")
            report.append("")
            report.append(f"Good Prompt: \"{example['good_prompt'][:80]}...\"")
            report.append(f"  Score: {example['good_metrics']['overall_score']}/10")
            report.append("")
            report.append(f"Improvement: {example['improvements']['overall_score']}%")
            report.append(f"Key Change: {example['improvement_note']}")
            report.append("")
        
        return "\n".join(report)
    
    def get_technique_examples(self, techniques_data):
        """
        Extract and format technique examples
        
        Args:
            techniques_data (dict): Dictionary containing techniques
            
        Returns:
            list: List of formatted technique examples
        """
        if not techniques_data or 'techniques' not in techniques_data:
            return []
        
        formatted = []
        
        for key, technique in techniques_data['techniques'].items():
            formatted.append({
                'name': technique['name'],
                'description': technique['description'],
                'bad_example': technique['bad'],
                'good_example': technique['good'],
                'key_elements': technique['key_elements']
            })
        
        return formatted


# Test the comparison engine
if __name__ == "__main__":
    engine = ComparisonEngine()
    
    print("=" * 60)
    print("TESTING COMPARISON ENGINE")
    print("=" * 60)
    
    # This will work once we create the JSON files
    print("\n✓ Comparison Engine initialized")
    print("  Ready to analyze examples")