"""Synthetic cross-check of the chain-rule term after source lock.

Compare each shell partial with the difference between live and held
finite differences along the same path, letting heavy contacts move.
No reference or result packet participates.
"""
import ctypes as ct
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.spatial.transform import Rotation

from bend_model import FLAGS, HERE, properties
from contact_panel import require
from fit_angles import angles
from fit_model import SLOTS
from funnel_model import initialize
from tip_coarse import pose

SOURCE = r'''
#include "response_model.cpp"
extern "C" int test(int n,const int* aa,const double* data,const double* xyz,
                    const double* b,const double* spring,const double* torsions,
                    int omit,int mode,double* out) {
    fit::Trial t(n,aa,data,xyz,b,spring,torsions,1,3);
    shell::Field f(t);
    t.p->omit_polar=omit;
    t.energy();
    // One update to a nonuniform field. Hold the resulting K for all probes.
    for (int g:t.p->active) {
        double& k=t.p->k[g];
        k+=t.p->credit(g)*elastic::bessel(k).response-k/3.;
    }
    t.energy();
    const double eps=1.e-6;
    int count=0;
    for (auto h:restore::windows(t,mode)) {
        const auto a=restore::change(t,h,eps),b2=restore::change(t,h,-eps);
        auto response=[&](const Chain& y) {
            return f.evaluate(t,y)-fit::evaluate(*t.p,y,3);
        };
        const double p=f.partial(t,a.x),q=f.partial(t,b2.x);
        const double r=response(a.x),s=response(b2.x);
        out[2*count]=(p-q)/(2.*eps);
        out[2*count+1]=(r-s)/(2.*eps);
        ++count;
    }
    return count;
}
'''


def main(work):
    cpp,binary = work/"probe.cpp",work/"probe.so"
    cpp.write_text(SOURCE)
    subprocess.run(["clang++",*FLAGS,"-I",str(HERE),str(cpp),"-o",str(binary)],check=True)
    lib = ct.CDLL(str(binary))
    i,p = ct.c_int,ct.c_void_p
    lib.funnel_offset.argtypes = [i]+[p]*6
    lib.funnel_offset.restype = i
    lib.test.argtypes = [i]+[p]*6+[i,i,p]
    lib.test.restype = i
    rng = np.random.default_rng(89310002)
    n = 20
    aa = np.arange(n,dtype=np.int32)
    data = properties(aa)
    springs = np.array([250.,345.,230.])
    base = np.array([[1.458,0.,0.],[0.,0.,0.],[-.5,1.44,0.],[-.9,2.1,1.]])
    for width in (4.,6.):
        bb = rng.normal(0.,width,(n,1,3))+base@Rotation.random(n,random_state=rng).as_matrix()
        t = initialize(lib,aa,data,springs,bb)
        fields = np.full(3*n,-1.)
        for j,g,b,*_ in t["sites"]:
            fields[3*j+SLOTS.index(g)] = b
        args = (aa,data,np.ascontiguousarray(pose(aa,t)),fields,springs,angles(bb))
        for mode in (2,3):
            for omit in (0,1):
                values = np.empty((3*n,2))
                m = lib.test(n,*(a.ctypes.data for a in args),omit,mode,values.ctypes.data)
                x,y = values[:m].T
                err,signal = max(abs(x-y)),max(abs(x))
                print(width,mode,omit,m,err,signal)
                require(signal>1.e-4 and err<1.e-5,"smooth directional response")


if __name__=="__main__":
    main(Path(sys.argv[1]))
