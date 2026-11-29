import unittest
import pipeline as p
class Strata(unittest.TestCase):
 def test_amplitudes_and_noise_are_not_pooled(self):
  rows=[]
  for amplitude,noise,a,b in [(30,2,.5,.75),(30,2,.5,.25),(100,2,.5,.75),(30,8,None,.5)]:
   rows.append(dict(family='pulse',amplitude_uV=amplitude,noise_sd_uV=noise,clean_diagnostic_spectra=[dict(window='hann',alpha_fraction=a)],diagnostic_spectra=[dict(window='hann',alpha_fraction=b)]))
  out=p.paired_spectral_summary(rows,True)
  by={(v['amplitude_uV'],v['noise_sd_uV']):v for v in out}
  self.assertEqual(len(by),3);self.assertEqual(by[30,2]['defined_pairs'],2)
  self.assertEqual(by[30,2]['mean_injected_minus_clean'],0)
  self.assertEqual(by[100,2]['mean_injected_minus_clean'],.25)
  self.assertIsNone(by[30,8]['mean_injected_minus_clean'])
