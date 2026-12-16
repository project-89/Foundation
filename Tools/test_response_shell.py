"""Compare solvent refresh with the original initialization on synthetic shapes."""
import ctypes as ct
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.spatial.transform import Rotation

from bend_model import FLAGS, HERE, properties
from contact_panel import require
from fit_model import SLOTS
from funnel_model import initialize
from tip_coarse import pose


def library(folder):
    source = folder/"shell_probe.cpp"
    source.write_text(r'''
#include "return_model.cpp"
#include "response_shell.hpp"
extern "C" void probe(int n, const int* aa, const double* data, int count,
                      const double* xyz, double* result) {
    shell::Calculator shell(n,aa,data);
    Chain x(n);
    for (int sample=0;sample<count;++sample) {
        for (Row& row:x) for (int atom=0;atom<=HYD;++atom) {
            row[atom]={xyz[0],xyz[1],xyz[2]};
            xyz+=3;
        }
        auto state=shell(x);
        *result++=state.burial;
        *result++=state.shielded;
        result=std::copy(state.b.begin(),state.b.end(),result);
    }
}
''')
    lib = folder/"shell_probe.so"
    subprocess.run(["clang++", *FLAGS, "-I", str(HERE), str(source), "-o", str(lib)], check=True)
    api = ct.CDLL(str(lib))
    i, p = ct.c_int, ct.c_void_p
    api.probe.argtypes = [i,p,p,i,p,p]
    api.probe.restype = None
    api.funnel_offset.argtypes = [i]+[p]*6
    api.funnel_offset.restype = i
    return api


def main(folder):
    lib = library(folder)
    rng = np.random.default_rng(22397)
    springs = np.array([250.,345.,230.])
    errors = np.zeros(3)
    largest = np.zeros(3)
    for first in (0, 3, 12, 18, 19):
        aa = np.roll(np.arange(40,dtype=np.int32)%20,-first)
        n, data = len(aa), properties(aa)
        frame = np.array([[1.458,0.,0.],[0.,0.,0.],[-.5,1.44,0.],[-.9,2.1,1.]])
        def sample(width):
            rotation = Rotation.random(n,random_state=rng).as_matrix()
            return rng.normal(0.,width,(n,1,3))+frame@rotation
        bb = sample(3.5)
        # Repeat the original after nearby, rigid and unrelated shapes to
        # detect accidental reuse of any geometry-dependent caches.
        shapes = [bb,bb+rng.normal(0.,1.e-5,bb.shape),bb@Rotation.random(random_state=rng).as_matrix()+4.,
                  sample(6.),sample(25.),bb]
        xyz = []
        expected = np.full((len(shapes),2+3*n),-1.)
        for j,x in enumerate(shapes):
            t = initialize(lib,aa,data,springs,x)
            xyz.append(pose(aa,t)[:,:5])
            expected[j,:2] = t["terms"]["burial"], t["terms"]["shielded"]
            for i,g,b,*_ in t["sites"]:
                expected[j,2+3*i+SLOTS.index(g)] = b
        xyz = np.ascontiguousarray(xyz)
        actual = np.empty_like(expected)
        lib.probe(n,aa.ctypes.data,data.ctypes.data,len(shapes),xyz.ctypes.data,actual.ctypes.data)
        require(np.array_equal(actual[0],actual[-1]),"cache dependence")
        require(np.max(abs(actual[0]-actual[2]))<1.e-8,"rigid motion")
        for k,c in enumerate((0,1,slice(2,None))):
            errors[k] = max(errors[k],np.max(abs(actual[:,c]-expected[:,c])))
            largest[k] = max(largest[k],np.max(abs(actual[:,c]-actual[0,c])))
        require(np.max(abs(actual-expected))<1.e-8,"initialization parity")
    require(min(largest)>1.e-3,"unchanged solvent component")
    print("max errors in burial, shielding and site fractions",errors)


if __name__=="__main__":
    main(Path(sys.argv[1]))
