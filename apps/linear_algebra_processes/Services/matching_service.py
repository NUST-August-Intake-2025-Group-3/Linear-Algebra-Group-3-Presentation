import numpy as np

class MatchingService:
    def _cosine_similarity(self, vec1, vec2):
        vec1 = np.array(vec1)
        vec2 = np.array(vec2)
        dot_product = np.dot(vec1, vec2)
        norm_vec1 = np.linalg.norm(vec1)
        norm_vec2 = np.linalg.norm(vec2)

        if norm_vec1 == 0 or norm_vec2 == 0:
            return 0
        return dot_product / (norm_vec1 * norm_vec2)

    def match_cvs(self, job_description, cvs):
        jd_vector = job_description.vector
        if not jd_vector:
            return []

        match_scores = []
        for cv in cvs:
            if cv.vector:
                score = self._cosine_similarity(jd_vector, cv.vector)
                match_scores.append({'cv': cv, 'score': score})

        match_scores.sort(key=lambda x: x['score'], reverse=True)
        return match_scores