try:
    from sentence_transformers import SentenceTransformer
except Exception as e:
    SentenceTransformer = None
    print(f"[WARN] sentence-transformers failed to import: {e}")

import numpy as np
from config import Config

class SemanticEvaluator:
    def __init__(self):
        # Load SBERT model (384-dim embeddings, fast and accurate)
        self.model = None
        if SentenceTransformer:
            try:
                self.model = SentenceTransformer(Config.SBERT_MODEL)
                print(f"[OK] SBERT model '{Config.SBERT_MODEL}' loaded")
            except Exception as e:
                print(f"[WARN] SBERT failed to load ({e}). Using fallback evaluation.")
    
    
    def compute_semantic_similarity(self, student_answer, reference_answer, key_concepts=None):
        """
        Calculate semantic similarity between answers
        If model is missing, fallback to concept coverage approximation
        """
        if not self.model: 
            # Fallback: Use concept coverage as proxy for semantic meaning
            if key_concepts:
                return self.compute_concept_coverage(student_answer, key_concepts) * 0.9
            return 0.0
        
        # Generate embeddings
        embeddings = self.model.encode([student_answer, reference_answer])
        student_emb = embeddings[0]
        reference_emb = embeddings[1]
        
        # Cosine similarity
        norm_student = np.linalg.norm(student_emb)
        norm_ref = np.linalg.norm(reference_emb)
        
        if norm_student == 0 or norm_ref == 0:
            return 0.0
            
        similarity = np.dot(student_emb, reference_emb) / (norm_student * norm_ref)
        
        # Normalize to 0-1 range (cosine can be -1 to 1)
        similarity = (similarity + 1) / 2
        
        return float(similarity)
    
    def compute_concept_coverage(self, student_answer, key_concepts):
        """
        Calculate what percentage of key concepts are mentioned
        Using Hybrid approach: String Match + Semantic Fallback
        """
        if not key_concepts:
            return 1.0
        
        student_lower = student_answer.lower()
        matched_count = 0
        
        # 1. String Matching
        unmatched_concepts = []
        for concept in key_concepts:
            if concept.lower() in student_lower:
                matched_count += 1
            else:
                unmatched_concepts.append(concept)
        
        # 2. Semantic Fallback for unmatched
        if unmatched_concepts and self.model:
            student_emb = self.model.encode(student_answer)
            concept_embs = self.model.encode(unmatched_concepts)
            
            for concept_emb in concept_embs:
                norm_student = np.linalg.norm(student_emb)
                norm_concept = np.linalg.norm(concept_emb)
                
                if norm_student > 0 and norm_concept > 0:
                    similarity = np.dot(student_emb, concept_emb) / (norm_student * norm_concept)
                    if similarity > 0.6:  # Slightly higher threshold for semantic match
                        matched_count += 1
        
        return min(float(matched_count / len(key_concepts)), 1.0)
    
    def compute_completeness(self, student_answer, reference_answer):
        """
        Calculate answer completeness based on length and relevance
        """
        student_len = len(student_answer.split())
        reference_len = len(reference_answer.split())
        
        if reference_len == 0:
            return 1.0
        
        # Length ratio (capped at 1.0)
        length_score = min(student_len / reference_len, 1.0)
        
        # Penalize very short answers only if < 4 words
        if student_len < 4 and student_len > 0:
            length_score *= 0.5
        
        return float(length_score)
    
    def evaluate_answer(self, student_answer, reference_answer, key_concepts, max_marks=10):
        """
        Complete evaluation with all three components
        """
        try:
            # Type safety
            student_answer = str(student_answer) if student_answer else ""
            reference_answer = str(reference_answer) if reference_answer else ""
            if not key_concepts: key_concepts = []

            # Calculate three components
            semantic_sim = self.compute_semantic_similarity(student_answer, reference_answer, key_concepts)
            concept_cov = self.compute_concept_coverage(student_answer, key_concepts)
            completeness = self.compute_completeness(student_answer, reference_answer)
            
            # Final score formula
            normalized_score = (
                0.5 * semantic_sim +
                0.3 * concept_cov +
                0.2 * completeness
            )
            
            # --- Strict Penalty ---
            # If concepts are totally missed, dampen the score
            if concept_cov < 0.25 and key_concepts:
                print("[WARN] Critical concepts missing. Penalizing score.")
                normalized_score *= 0.4
                semantic_sim *= 0.4 # Reflect in breakdown too? No, keep breakdown clean.
            
            final_score = normalized_score * max_marks
            
            return {
                'semantic_similarity': float(round(semantic_sim, 3)),
                'concept_coverage': float(round(concept_cov, 3)),
                'completeness': float(round(completeness, 3)),
                'normalized_score': float(round(normalized_score, 3)),
                'final_score': float(round(final_score, 2)),
                'max_marks': max_marks
            }
        except Exception as e:
            print(f"[ERROR] Evaluation Logic Error: {e}")
            # Fallback result to prevent crash
            return {
                'semantic_similarity': 0.0,
                'concept_coverage': 0.0,
                'completeness': 1.0, # Give points for effort?
                'normalized_score': 0.0,
                'final_score': 0.0,
                'max_marks': max_marks,
                'error': str(e)
            }

# Global instance
evaluator = SemanticEvaluator()
