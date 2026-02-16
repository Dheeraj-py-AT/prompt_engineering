"""
Prompt Analyzer Module
----------------------
Analyzes and scores prompts based on quality metrics
"""

# import textstat
import re


class PromptAnalyzer:
    """Analyzes prompt quality using various metrics"""
    
    def __init__(self):
        """Initialize the analyzer"""
        pass
    
    def analyze_prompt(self, prompt):
        """
        Analyze a single prompt and return quality metrics
        
        Args:
            prompt (str): The prompt text to analyze
            
        Returns:
            dict: Dictionary containing various quality metrics
        """
        metrics = {
            'word_count': self._count_words(prompt),
            'character_count': len(prompt),
            'specificity_score': self._calculate_specificity(prompt),
            'clarity_score': self._calculate_clarity(prompt),
            'structure_score': self._calculate_structure(prompt),
            'actionability_score': self._calculate_actionability(prompt),
            'overall_score': 0  # Will be calculated below
        }
        
        # Calculate overall score (average of component scores)
        scores = [
            metrics['specificity_score'],
            metrics['clarity_score'],
            metrics['structure_score'],
            metrics['actionability_score']
        ]
        metrics['overall_score'] = round(sum(scores) / len(scores), 1)
        
        return metrics
    
    def _count_words(self, text):
        """Count words in text"""
        return len(text.split())
    
    def _calculate_specificity(self, prompt):
        """
        Calculate how specific the prompt is
        
        Looks for:
        - Numbers and measurements
        - Specific requirements
        - Examples
        - Constraints
        
        Returns score 0-10
        """
        score = 0
        
        # Check for numbers (indicates specific requirements)
        if re.search(r'\d+', prompt):
            score += 2
        
        # Check for specific keywords
        specific_keywords = [
            'exactly', 'must', 'should', 'include', 'format',
            'example', 'specific', 'detailed', 'precise'
        ]
        for keyword in specific_keywords:
            if keyword.lower() in prompt.lower():
                score += 1
        
        # Check for format specifications (bullets, tables, etc.)
        format_indicators = ['bullet', 'table', 'list', 'paragraph', 'section']
        for indicator in format_indicators:
            if indicator.lower() in prompt.lower():
                score += 1
        
        # Longer prompts tend to be more specific
        word_count = self._count_words(prompt)
        if word_count > 50:
            score += 2
        elif word_count > 20:
            score += 1
        
        return min(score, 10)  # Cap at 10
    
    def _calculate_clarity(self, prompt):
        """
        Calculate how clear and understandable the prompt is
        
        Uses readability metrics and sentence structure
        
        Returns score 0-10
        """
        score = 10  # Start with perfect score, deduct for issues
        
        # Check if prompt is too vague
        vague_words = ['something', 'anything', 'stuff', 'things', 'good', 'nice']
        vague_count = sum(1 for word in vague_words if word in prompt.lower())
        score -= vague_count * 2
        
        # Check if prompt is too short (likely unclear)
        word_count = self._count_words(prompt)
        if word_count < 5:
            score -= 3
        elif word_count < 10:
            score -= 1
        
        # Check for question marks (often indicates clear request)
        if '?' in prompt:
            score += 1
        
        # Check for complete sentences
        if prompt.strip().endswith(('.', '?', '!')):
            score += 1
        
        return max(0, min(score, 10))  # Keep between 0-10
    
    def _calculate_structure(self, prompt):
        """
        Calculate how well-structured the prompt is
        
        Looks for:
        - Multiple sentences
        - Clear sections
        - Numbered lists
        - Bullet points
        
        Returns score 0-10
        """
        score = 0
        
        # Check for numbered lists
        if re.search(r'\d+\.', prompt):
            score += 3
        
        # Check for bullet points or dashes
        if re.search(r'[-•*]', prompt):
            score += 2
        
        # Check for line breaks (indicates structure)
        if '\n' in prompt:
            score += 2
        
        # Check for multiple sentences
        sentence_count = len(re.split(r'[.!?]+', prompt))
        if sentence_count > 3:
            score += 2
        elif sentence_count > 1:
            score += 1
        
        # Check for colons (often indicate structure)
        if ':' in prompt:
            score += 1
        
        return min(score, 10)  # Cap at 10
    
    def _calculate_actionability(self, prompt):
        """
        Calculate how actionable the prompt is
        
        Looks for clear action verbs and deliverables
        
        Returns score 0-10
        """
        score = 0
        
        # Action verbs that indicate clear requests
        action_verbs = [
            'write', 'create', 'generate', 'analyze', 'explain',
            'summarize', 'compare', 'calculate', 'design', 'build',
            'list', 'describe', 'provide', 'show', 'demonstrate'
        ]
        
        # Count action verbs
        verb_count = sum(1 for verb in action_verbs if verb in prompt.lower())
        score += min(verb_count * 2, 6)  # Max 6 points from verbs
        
        # Check for output specifications
        output_keywords = [
            'output', 'result', 'deliverable', 'format',
            'response', 'answer', 'solution'
        ]
        for keyword in output_keywords:
            if keyword.lower() in prompt.lower():
                score += 1
        
        # Check for constraints (makes it more actionable)
        constraint_keywords = ['within', 'under', 'maximum', 'minimum', 'limit']
        for keyword in constraint_keywords:
            if keyword.lower() in prompt.lower():
                score += 1
        
        return min(score, 10)  # Cap at 10
    
    def compare_prompts(self, bad_prompt, good_prompt):
        """
        Compare two prompts and show improvement
        
        Args:
            bad_prompt (str): The poor quality prompt
            good_prompt (str): The improved prompt
            
        Returns:
            dict: Comparison metrics and improvement percentages
        """
        bad_metrics = self.analyze_prompt(bad_prompt)
        good_metrics = self.analyze_prompt(good_prompt)
        
        comparison = {
            'bad_prompt': bad_prompt,
            'good_prompt': good_prompt,
            'bad_metrics': bad_metrics,
            'good_metrics': good_metrics,
            'improvements': {}
        }
        
        # Calculate improvements for each metric
        for metric in ['word_count', 'specificity_score', 'clarity_score', 
                      'structure_score', 'actionability_score', 'overall_score']:
            bad_val = bad_metrics[metric]
            good_val = good_metrics[metric]
            
            if bad_val > 0:
                improvement = ((good_val - bad_val) / bad_val) * 100
            else:
                improvement = float('inf') if good_val > 0 else 0
            
            comparison['improvements'][metric] = round(improvement, 1)
        
        return comparison
    
    def get_recommendations(self, metrics):
        """
        Provide recommendations to improve a prompt
        
        Args:
            metrics (dict): Prompt quality metrics
            
        Returns:
            list: List of improvement recommendations
        """
        recommendations = []
        
        if metrics['specificity_score'] < 5:
            recommendations.append(
                "🎯 Add specific details: numbers, measurements, exact requirements"
            )
        
        if metrics['clarity_score'] < 5:
            recommendations.append(
                "💡 Be more clear: avoid vague words like 'something', 'good', 'nice'"
            )
        
        if metrics['structure_score'] < 5:
            recommendations.append(
                "📋 Improve structure: use numbered lists, bullet points, or clear sections"
            )
        
        if metrics['actionability_score'] < 5:
            recommendations.append(
                "✅ Use action verbs: write, create, analyze, explain, etc."
            )
        
        if metrics['word_count'] < 10:
            recommendations.append(
                "📝 Add more context: your prompt is too short"
            )
        
        if not recommendations:
            recommendations.append(
                "🌟 Great prompt! All metrics look good."
            )
        
        return recommendations


# Test the analyzer
if __name__ == "__main__":
    analyzer = PromptAnalyzer()
    
    print("=" * 60)
    print("TESTING PROMPT ANALYZER")
    print("=" * 60)
    
    # Test bad prompt
    bad = "write email"
    print(f"\n📧 Bad Prompt: '{bad}'")
    bad_metrics = analyzer.analyze_prompt(bad)
    print(f"Overall Score: {bad_metrics['overall_score']}/10")
    print(f"Recommendations:")
    for rec in analyzer.get_recommendations(bad_metrics):
        print(f"  {rec}")
    
    # Test good prompt
    good = "Write a professional email to a client apologizing for a 2-day project delay. Tone: apologetic but confident. Length: 150 words. Include: reason (team illness), new deadline (Friday), and offer (10% discount)."
    print(f"\n📧 Good Prompt: '{good[:80]}...'")
    good_metrics = analyzer.analyze_prompt(good)
    print(f"Overall Score: {good_metrics['overall_score']}/10")
    
    # Compare
    print(f"\n📊 IMPROVEMENT:")
    comparison = analyzer.compare_prompts(bad, good)
    print(f"Overall Score: {comparison['improvements']['overall_score']}% better")
    print(f"Word Count: {comparison['improvements']['word_count']}% more detailed")