"""
Visualizer Module
-----------------
Creates visualizations comparing bad vs good prompts
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os


class PromptVisualizer:
    """Creates visualizations for prompt comparisons"""
    
    def __init__(self, output_dir='outputs'):
        """
        Initialize visualizer
        
        Args:
            output_dir (str): Directory to save visualizations
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Set style
        sns.set_style("whitegrid")
        plt.rcParams['figure.facecolor'] = 'white'
        plt.rcParams['axes.facecolor'] = 'white'
    
    def plot_score_comparison(self, analyzed_examples):
        """
        Create bar chart comparing bad vs good prompt scores
        
        Args:
            analyzed_examples (list): List of analyzed examples
        """
        print("\n📊 Creating score comparison chart...")
        
        # Extract data
        tasks = [ex['task'] for ex in analyzed_examples]
        bad_scores = [ex['bad_metrics']['overall_score'] for ex in analyzed_examples]
        good_scores = [ex['good_metrics']['overall_score'] for ex in analyzed_examples]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(tasks))
        width = 0.35
        
        # Create bars
        bars1 = ax.bar(x - width/2, bad_scores, width, label='Bad Prompt', 
                       color='#e74c3c', alpha=0.8, edgecolor='black')
        bars2 = ax.bar(x + width/2, good_scores, width, label='Good Prompt', 
                       color='#2ecc71', alpha=0.8, edgecolor='black')
        
        # Add value labels on bars
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.1f}',
                       ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        # Customize
        ax.set_xlabel('Task Type', fontsize=12, fontweight='bold')
        ax.set_ylabel('Overall Score (0-10)', fontsize=12, fontweight='bold')
        ax.set_title('Bad vs Good Prompts: Quality Score Comparison', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.set_xticks(x)
        ax.set_xticklabels(tasks, rotation=45, ha='right')
        ax.legend(loc='upper left', fontsize=11)
        ax.set_ylim([0, 11])
        ax.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'score_comparison.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {filepath}")
        plt.close()
    
    def plot_improvement_percentages(self, analyzed_examples):
        """
        Create horizontal bar chart showing improvement percentages
        
        Args:
            analyzed_examples (list): List of analyzed examples
        """
        print("\n📈 Creating improvement chart...")
        
        # Extract data
        tasks = [ex['task'] for ex in analyzed_examples]
        improvements = [ex['improvements']['overall_score'] for ex in analyzed_examples]
        
        # Sort by improvement
        sorted_data = sorted(zip(tasks, improvements), key=lambda x: x[1], reverse=True)
        tasks_sorted, improvements_sorted = zip(*sorted_data)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create horizontal bars
        colors = ['#27ae60' if imp > 200 else '#3498db' if imp > 100 else '#f39c12' 
                  for imp in improvements_sorted]
        bars = ax.barh(range(len(tasks_sorted)), improvements_sorted, 
                       color=colors, edgecolor='black', linewidth=1.5)
        
        # Add value labels
        for i, (bar, imp) in enumerate(zip(bars, improvements_sorted)):
            ax.text(imp + 10, i, f'{imp:.0f}%', 
                   va='center', fontsize=11, fontweight='bold')
        
        # Customize
        ax.set_yticks(range(len(tasks_sorted)))
        ax.set_yticklabels(tasks_sorted, fontsize=11)
        ax.set_xlabel('Improvement Percentage (%)', fontsize=12, fontweight='bold')
        ax.set_title('Prompt Quality Improvement: Bad → Good', 
                    fontsize=14, fontweight='bold', pad=20)
        ax.grid(axis='x', alpha=0.3)
        
        # Add reference line
        ax.axvline(x=100, color='red', linestyle='--', linewidth=2, alpha=0.5, 
                  label='100% improvement')
        ax.legend(loc='lower right')
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'improvement_chart.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {filepath}")
        plt.close()
    
    def plot_metric_breakdown(self, analyzed_examples):
        """
        Create radar chart showing metric breakdown for bad vs good prompts
        
        Args:
            analyzed_examples (list): List of analyzed examples
        """
        print("\n🎯 Creating metric breakdown chart...")
        
        # Calculate average scores for each metric
        metrics = ['Specificity', 'Clarity', 'Structure', 'Actionability']
        
        bad_avgs = []
        good_avgs = []
        
        metric_keys = ['specificity_score', 'clarity_score', 
                      'structure_score', 'actionability_score']
        
        for key in metric_keys:
            bad_avg = np.mean([ex['bad_metrics'][key] for ex in analyzed_examples])
            good_avg = np.mean([ex['good_metrics'][key] for ex in analyzed_examples])
            bad_avgs.append(bad_avg)
            good_avgs.append(good_avg)
        
        # Create figure with subplots
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Left: Grouped bar chart
        x = np.arange(len(metrics))
        width = 0.35
        
        bars1 = ax1.bar(x - width/2, bad_avgs, width, label='Bad Prompt', 
                       color='#e74c3c', alpha=0.8, edgecolor='black')
        bars2 = ax1.bar(x + width/2, good_avgs, width, label='Good Prompt', 
                       color='#2ecc71', alpha=0.8, edgecolor='black')
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax1.text(bar.get_x() + bar.get_width()/2., height,
                        f'{height:.1f}',
                        ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax1.set_xlabel('Quality Metric', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Average Score (0-10)', fontsize=11, fontweight='bold')
        ax1.set_title('Average Metric Scores', fontsize=13, fontweight='bold')
        ax1.set_xticks(x)
        ax1.set_xticklabels(metrics, rotation=45, ha='right')
        ax1.legend()
        ax1.set_ylim([0, 11])
        ax1.grid(axis='y', alpha=0.3)
        
        # Right: Line chart showing improvement
        improvements = [(good - bad) for bad, good in zip(bad_avgs, good_avgs)]
        
        ax2.plot(metrics, improvements, marker='o', linewidth=3, 
                markersize=10, color='#3498db', label='Improvement')
        ax2.fill_between(range(len(metrics)), improvements, alpha=0.3, color='#3498db')
        
        # Add value labels
        for i, imp in enumerate(improvements):
            ax2.text(i, imp + 0.2, f'+{imp:.1f}', 
                    ha='center', fontsize=10, fontweight='bold')
        
        ax2.set_xlabel('Quality Metric', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Score Improvement', fontsize=11, fontweight='bold')
        ax2.set_title('Improvement by Metric', fontsize=13, fontweight='bold')
        ax2.set_xticks(range(len(metrics)))
        ax2.set_xticklabels(metrics, rotation=45, ha='right')
        ax2.grid(alpha=0.3)
        ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'metric_breakdown.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {filepath}")
        plt.close()
    
    def plot_before_after_example(self, example, example_id=1):
        """
        Create visual comparison of one specific example
        
        Args:
            example (dict): Single analyzed example
            example_id (int): ID for filename
        """
        print(f"\n🔍 Creating before/after example #{example_id}...")
        
        fig, ax = plt.subplots(figsize=(14, 8))
        ax.axis('off')
        
        # Title
        fig.suptitle(f'Example: {example["task"]}', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Bad prompt section
        bad_text = (
            f'❌ BAD PROMPT (Score: {example["bad_metrics"]["overall_score"]}/10)\n\n'
            f'"{example["bad_prompt"]}"\n\n'
            f'Output:\n"{example["bad_output"][:200]}..."'
        )
        
        ax.text(0.05, 0.70, bad_text, 
               fontsize=11, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='#ffcccc', 
                        edgecolor='#e74c3c', linewidth=2, alpha=0.8),
               wrap=True, family='monospace')
        
        # Good prompt section
        good_text = (
            f'✅ GOOD PROMPT (Score: {example["good_metrics"]["overall_score"]}/10)\n\n'
            f'"{example["good_prompt"][:150]}..."\n\n'
            f'Output:\n"{example["good_output"][:200]}..."'
        )
        
        ax.text(0.05, 0.35, good_text,
               fontsize=11, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='#ccffcc', 
                        edgecolor='#2ecc71', linewidth=2, alpha=0.8),
               wrap=True, family='monospace')
        
        # Improvement note
        improvement_text = (
            f'📈 IMPROVEMENT: {example["improvements"]["overall_score"]:.0f}%\n'
            f'{example["improvement_note"]}'
        )
        
        ax.text(0.05, 0.05, improvement_text,
               fontsize=10, verticalalignment='top', style='italic',
               bbox=dict(boxstyle='round', facecolor='#e3f2fd', 
                        edgecolor='#2196f3', linewidth=2, alpha=0.8))
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, f'example_{example_id}_comparison.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {filepath}")
        plt.close()
    
    def create_technique_summary(self, techniques):
        """
        Create visual summary of prompt engineering techniques
        
        Args:
            techniques (list): List of technique dictionaries
        """
        print("\n🎓 Creating techniques summary chart...")
        
        fig, ax = plt.subplots(figsize=(14, 10))
        ax.axis('off')
        
        # Title
        fig.suptitle('5 Key Prompt Engineering Techniques', 
                    fontsize=18, fontweight='bold', y=0.98)
        
        # Create boxes for each technique
        y_positions = [0.80, 0.62, 0.44, 0.26, 0.08]
        colors = ['#e3f2fd', '#fff3e0', '#f3e5f5', '#e8f5e9', '#fce4ec']
        
        for i, (technique, y_pos, color) in enumerate(zip(techniques, y_positions, colors), 1):
            text = (
                f'{i}. {technique["name"].upper()}\n'
                f'{technique["description"]}\n\n'
                f'❌ Bad: "{technique["bad_example"][:60]}..."\n'
                f'✅ Good: "{technique["good_example"][:60]}..."'
            )
            
            ax.text(0.05, y_pos, text,
                   fontsize=10, verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor=color, 
                            edgecolor='black', linewidth=1.5, alpha=0.9),
                   wrap=True)
        
        plt.tight_layout()
        filepath = os.path.join(self.output_dir, 'techniques_summary.png')
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        print(f"✓ Saved: {filepath}")
        plt.close()
    
    def generate_all_visualizations(self, analyzed_examples, techniques):
        """
        Generate all visualizations at once
        
        Args:
            analyzed_examples (list): List of analyzed examples
            techniques (list): List of techniques
        """
        print("\n" + "=" * 60)
        print("GENERATING ALL VISUALIZATIONS")
        print("=" * 60)
        
        # Create all charts
        self.plot_score_comparison(analyzed_examples)
        self.plot_improvement_percentages(analyzed_examples)
        self.plot_metric_breakdown(analyzed_examples)
        
        # Create example comparisons (first 3 examples)
        for i, example in enumerate(analyzed_examples[:3], 1):
            self.plot_before_after_example(example, i)
        
        # Create technique summary
        self.create_technique_summary(techniques)
        
        print("\n" + "=" * 60)
        print("✓ ALL VISUALIZATIONS COMPLETE!")
        print(f"✓ Saved to: {self.output_dir}/")
        print("=" * 60)


# Test the visualizer
if __name__ == "__main__":
    print("=" * 60)
    print("TESTING VISUALIZER")
    print("=" * 60)
    
    visualizer = PromptVisualizer()
    print("\n✓ Visualizer initialized")
    print(f"  Output directory: {visualizer.output_dir}")