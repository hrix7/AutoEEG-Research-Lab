import unittest,math,cmath
import pipeline as p
class Welch(unittest.TestCase):
 def test_overlapping_hann_average_against_direct_complex_oracle(self):
  fs=128;x=[3*math.sin(2*math.pi*10*i/fs)+math.cos(2*math.pi*20*i/fs) for i in range(256)]
  result=p.welch_summary(x,fs);powers={}
  for f in range(1,41):
   values=[]
   for start in (0,64,128):
    segment=x[start:start+128];center=sum(segment)/128;w=[.5-.5*math.cos(2*math.pi*i/127) for i in range(128)]
    z=sum((v-center)*weight*cmath.exp(-2j*math.pi*f*i/fs) for i,(v,weight) in enumerate(zip(segment,w)))
    values.append(2*abs(z)**2/(fs*sum(v*v for v in w)))
   powers[f]=sum(values)/3
  self.assertEqual(result['segments'],3);self.assertEqual(result['peak_hz'],10)
  self.assertAlmostEqual(result['alpha_fraction'],sum(powers[f] for f in range(8,13))/sum(powers.values()),places=12)
 def test_tail_undefined_and_invalid(self):
  r=p.welch_summary([0]*166,83);self.assertEqual(r['discarded_tail_samples'],41);self.assertIsNone(r['alpha_fraction'])
  for x,fs in [([0]*127,128),([0]*128,True),([float('nan')]*128,128)]:
   with self.assertRaises(ValueError):p.welch_summary(x,fs)
