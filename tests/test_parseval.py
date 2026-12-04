import math,statistics,unittest
import pipeline as p
class SpectralEnergy(unittest.TestCase):
 def test_full_hann_grid_conserves_weighted_time_energy(self):
  fs=82
  signal=[7+math.sin(2*math.pi*10.3*i/fs)+.3*(-1)**i for i in range(fs)]
  centered=[v-statistics.mean(signal) for v in signal]
  for window in ('rectangular','hann'):
   weights=[1 if window=='rectangular' else .5-.5*math.cos(2*math.pi*i/(fs-1)) for i in range(fs)]
   weighted=[a*b for a,b in zip(centered,weights)];energy=sum(v*v for v in weighted)/sum(w*w for w in weights)
   edges=(sum(weighted)**2+sum(v*(-1)**i for i,v in enumerate(weighted))**2)/(fs*sum(w*w for w in weights))
   integrated=sum(p.spectral_power(signal,fs,f,window) for f in range(1,41))+edges
   self.assertAlmostEqual(integrated,energy,places=12)
