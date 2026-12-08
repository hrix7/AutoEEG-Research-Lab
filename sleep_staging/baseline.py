"""Sleep-EDF epoch feature baseline; explicitly separate from synthetic EEG."""
import argparse, json, unittest
import numpy as np

STAGES = {"Sleep stage W":0,"Sleep stage 1":1,"Sleep stage 2":2,
          "Sleep stage 3":3,"Sleep stage 4":3,"Sleep stage R":4}

def features(x, fs):
    x = np.asarray(x, dtype=float)
    if x.ndim != 1 or len(x) != 30*fs or not np.isfinite(x).all():
        raise ValueError("Expected one finite 30-second epoch")
    p = abs(np.fft.rfft((x-x.mean())*np.hanning(len(x))))**2
    f = np.fft.rfftfreq(len(x), 1/fs)
    total = p[(f>=0.5)&(f<30)].sum()
    if total <= 0:
        raise ValueError("No usable spectral power")
    return [float(p[(f>=a)&(f<b)].sum()/total) for a,b in [(0.5,4),(4,8),(8,12),(12,16),(16,30)]]

def run(manifest):
    import csv, mne
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import f1_score, cohen_kappa_score
    from sklearn.model_selection import GroupShuffleSplit
    X,y,g=[],[],[]
    with open(manifest) as handle:
        for row in csv.DictReader(handle):
            raw=mne.io.read_raw_edf(row["psg"], preload=True, verbose="ERROR")
            raw.set_annotations(mne.read_annotations(row["hypnogram"]))
            events,_=mne.events_from_annotations(raw,event_id={k:v+1 for k,v in STAGES.items()},chunk_duration=30,verbose="ERROR")
            fs=round(raw.info["sfreq"])
            if raw.info["sfreq"] != fs: raise ValueError("Noninteger sampling rate")
            signal=raw.get_data(picks=["EEG Fpz-Cz"])[0]
            for start,_,stage in events:
                start-=raw.first_samp
                if start<0 or start+30*fs>len(signal): continue
                X.append(features(signal[start:start+30*fs],fs)); y.append(stage-1); g.append(row["subject"])
    tr,te=next(GroupShuffleSplit(n_splits=1,test_size=.25,random_state=42).split(X,y,g))
    X,y,g=map(np.asarray,(X,y,g))
    if set(g[tr])&set(g[te]) or set(y[tr])!=set(range(5)) or set(y[te])!=set(range(5)):
        raise ValueError("Need disjoint subjects and all five stages in both partitions")
    model=RandomForestClassifier(n_estimators=100,random_state=42,n_jobs=1).fit(X[tr],y[tr])
    pred=model.predict(X[te])
    print(json.dumps({"dataset":"sleep-edfx/1.0.0","seed":42,"train_subjects":len(set(g[tr])),"test_subjects":len(set(g[te])),"macro_f1":f1_score(y[te],pred,average="macro"),"kappa":cohen_kappa_score(y[te],pred)},allow_nan=False))

class Test(unittest.TestCase):
    def test_alpha(self):
        t=np.arange(3000)/100
        self.assertGreater(features(np.sin(2*np.pi*10*t),100)[2],.99)
    def test_invalid(self):
        with self.assertRaises(ValueError): features(np.zeros(3000),100)
    def test_stage_merge(self):
        self.assertEqual(STAGES["Sleep stage 3"],STAGES["Sleep stage 4"])

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--manifest"); p.add_argument("--test",action="store_true"); a=p.parse_args()
    if a.test: unittest.main(argv=["tests"])
    elif a.manifest: run(a.manifest)
    else: p.error("Provide --manifest or --test")
