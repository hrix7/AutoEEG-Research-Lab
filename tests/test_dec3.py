import unittest
import pipeline as p
class SegmentDiagnostic(unittest.TestCase):
 def test_known_nonstationary_end_segments_and_flat(self):
  r=p.welch_transition_probe(128)['summary']
  self.assertEqual(r['segment_starts_samples'],[0,64,128])
  self.assertEqual(r['segment_peak_hz'][0],10);self.assertEqual(r['segment_peak_hz'][-1],20)
  self.assertEqual(p.welch_summary([0]*256,128)['segment_peak_hz'],[None,None,None])
  self.assertEqual(r['discarded_tail_samples'],0)
