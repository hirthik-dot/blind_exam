import torch
import numpy as np
from PIL import Image
import io
from facenet_pytorch import MTCNN, InceptionResnetV1

class FaceRecognizer:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        # Face detector + embedding model
        self.mtcnn = MTCNN(image_size=160, margin=0, device=self.device)
        self.model = InceptionResnetV1(pretrained="vggface2").eval().to(self.device)
        print("[OK] Face Recognition models loaded")
    
    def get_embedding(self, image_bytes):
        """Return 1D face embedding array, or None if no face."""
        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        face = self.mtcnn(img)

        if face is None:
            return None

        with torch.no_grad():
            emb = self.model(face.unsqueeze(0).to(self.device)).cpu().numpy()[0]

        return emb
    
    def detect_face(self, image_path):
        """Detect face from file path"""
        try:
            with open(image_path, 'rb') as f:
                return self.get_embedding(f.read())
        except Exception as e:
            print(f"Error detecting face: {e}")
            return None
    
    def register_student(self, image_paths):
        """Register student by averaging embeddings from multiple images"""
        embeddings = []
        
        for img_path in image_paths:
            try:
                with open(img_path, 'rb') as f:
                    emb = self.get_embedding(f.read())
                    if emb is not None:
                        embeddings.append(emb)
            except Exception as e:
                print(f"Error processing {img_path}: {e}")
        
        if not embeddings:
            return None
            
        # Average all embeddings for robustness
        avg_embedding = np.mean(embeddings, axis=0)
        return avg_embedding
    
    def verify_face(self, image_bytes, stored_embedding, threshold=0.7):
        """Verify if face matches stored embedding"""
        current_emb = self.get_embedding(image_bytes)
        
        if current_emb is None:
            return False, 0.0
        
        stored_vec = np.array(stored_embedding, dtype='float32')
        current_vec = np.array(current_emb, dtype='float32')
        
        # Cosine similarity
        num = np.dot(stored_vec, current_vec)
        den = np.linalg.norm(stored_vec) * np.linalg.norm(current_vec)
        similarity = float(num / den)
        
        is_match = similarity > threshold
        return is_match, similarity
    
    @staticmethod
    def cosine_similarity(embedding1, embedding2):
        """Calculate cosine similarity between two embeddings"""
        dot_product = np.dot(embedding1, embedding2)
        norm1 = np.linalg.norm(embedding1)
        norm2 = np.linalg.norm(embedding2)
        return dot_product / (norm1 * norm2)

# Global instance
face_recognizer = FaceRecognizer()
