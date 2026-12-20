import unittest
from analysis.risk_scoring import score_conflict
class RiskTests(unittest.TestCase):
 def test_no_indicators_uncertain(self): self.assertEqual(score_conflict(confidence=.9)['riskLevel'],'UNCERTAIN')
 def test_high_ttc_and_pet(self): self.assertEqual(score_conflict(ttc=1,pet=.2,trajectory_intersection=True,confidence=.9)['riskLevel'],'HIGH')
 def test_low_confidence_uncertain(self): self.assertEqual(score_conflict(ttc=1,confidence=.1)['riskLevel'],'UNCERTAIN')
 def test_score_bounded(self): self.assertLessEqual(score_conflict(ttc=.1,pet=.1,evasive=True,closest_approach=1,trajectory_intersection=True,confidence=.9)['riskScore'],100)
if __name__=='__main__':unittest.main()
