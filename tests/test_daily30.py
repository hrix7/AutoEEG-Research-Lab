import unittest,math
import pipeline as p
class SpectralRange(unittest.TestCase):
 def test_large_sine_has_representable_power(self):
  xs=[1e152*math.sin(2*math.pi*10*i/128) for i in range(256)]
  self.assertTrue(math.isclose(p.spectral_power(xs,128,10),1e304,rel_tol=1e-12))
 def test_large_sampling_rate_does_not_overflow_phase_or_denominator(self):
  xs=[math.cos(2*math.pi*i/8) for i in range(16)]
  value=p.spectral_power(xs,1e308,1.25e307)
  self.assertGreater(value,0);self.assertTrue(math.isclose(value,8e-308,rel_tol=1e-12))
