import unittest
import pipeline as p
class PairedSpectra(unittest.TestCase):
 def case(self,a,b):return dict(family='pulse',clean_diagnostic_spectra=[dict(window='hann',alpha_fraction=a)],diagnostic_spectra=[dict(window='hann',alpha_fraction=b)])
 def test_signed_changes_and_undefined_pairs(self):
  rows=p.paired_spectral_summary([self.case(.5,.75),self.case(.5,.25),self.case(None,.7)])
  self.assertEqual(rows,[dict(family='pulse',window='hann',defined_pairs=2,mean_injected_minus_clean=0.,minimum=-.25,maximum=.25)])
  self.assertIsNone(p.paired_spectral_summary([self.case(None,None)])[0]['minimum'])
 def test_invalid_fraction(self):
  for v in (True,-.1,1.1,float('nan'),float('inf')):
   with self.assertRaises(ValueError):p.paired_spectral_summary([self.case(v,.5)])
