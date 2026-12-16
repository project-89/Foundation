"""End-to-end numerical checks on synthetic inputs only."""
from pathlib import Path
import sys

import numpy as np

from contact_panel import require
from funnel_contacts import verify, _contacts
from funnel_model import ARMS, library, predict
from funnel_score import _self_test


def main(work):
    lib = library(work)
    _self_test()
    rng = np.random.default_rng(890001)
    spring = np.array([250.,345.,230.])
    checked = gains = 0
    for j in range(3):
        aa = np.roll(np.arange(20,dtype=np.int32),j*4)
        centers = rng.normal(0.,3.5,(len(aa),1,3))
        bb = centers+np.array([[1.458,0,0],[0,0,0],[-.5,1.44,0],[-.9,2.1,1.]])[None,:,:]
        result,t = predict(lib,spring,dict(sequence=aa,bb=bb.tolist()))
        for name,(rule,_,live) in ARMS.items():
            for r in result[name]:
                verify(aa,t,r,rule,spring)
                checked += 1
                if rule==3 and live:
                    atoms = [{k:np.array(v) for k,v in sites.items()} for sites in r["atoms"]]
                    ts = dict(t,bb=r["bb"])
                    pin,flex = (_contacts(aa,ts,atoms,x) for x in (2,3))
                    require(all(flex.get(k,0.)>=v-1.e-10 for k,v in pin.items()),"cone maximum")
                    gains += sum(v>pin.get(k,0.)+1.e-10 for k,v in flex.items())
    require(gains>0,"strict case")
    print(checked,"synthetic endpoints,",gains,"same-pose contact gains")


if __name__=="__main__":
    main(Path(sys.argv[1]))
