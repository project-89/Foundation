"""Blind counterfactual projection. This module has no plant or fixture imports."""
from pathlib import Path
import importlib.util
import sys

import numpy as np
from scipy.special import i0, i1

ROOT = Path(__file__).resolve().parents[1]
METRIC = ROOT/"experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py"
spec = importlib.util.spec_from_file_location("projection_metrics",METRIC)
cm = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = cm
spec.loader.exec_module(cm)
TIE = 1.e-9
MODES = ("living","fixed","replay","rounded","swap","sham","blind")
SAMPLES = (0,1,2,4,8,12,16,24)


def composite(rows, b):
    """Canonical diagnostic on the persistent weighted triangle and old edge."""
    out = []
    i,j = np.array([0,1,1,2]),np.array([1,2,3,3])
    for row,scale in zip(rows,b,strict=True):
        x,y,z = row[:3]
        W = np.zeros((4,4))
        W[i,j] = row[3:7]*[1.,.75*scale,.25*scale,4.]
        W += W.T.copy()
        phases = np.array([0.,x,np.pi/2+y,np.pi/2+z])
        m = cm.compute_all_canon_metrics(phases,np.ones(4),W,W>0)
        out.append([m.C,m.I_phase,m.rho,m.K_bar,m.B_fb,m.NPD])
    return np.asarray(out)


def identify(trace):
    """Invert the first three local velocities under the known calibration law."""
    h = .025
    k = np.full(len(trace),2.2)
    remote = []
    for i in range(3):
        pull = (trace[:,i]-trace[:,i+1])/h
        gap = np.arcsin(pull/(4*np.log(i0(k))))
        remote.append(trace[:,i]-gap)
        k = k + h*.5*(np.cos(gap)*i1(k)/i0(k)-k/3)
    _,u,v = remote
    speed = u/(trace[:,0]-trace[:,1])
    pin = ((trace[:,1]-trace[:,2])-(v-u)/speed)/(h*np.sin(u))
    if not np.isfinite([pin,speed]).all():
        raise ValueError("uninformative calibration")
    return np.clip(pin,0.,2.),np.clip(speed,.001,1.5)


def project(b, seed, pin, speed, law, release):
    """Reduced model. Prescribed no-load latch relaxation and linear elastic strut."""
    dt = .1
    k = np.column_stack((np.full(len(b),2.2),seed,seed,np.full(len(b),2.2)))
    w = np.column_stack((np.ones_like(b),.75*b,.25*b,np.full_like(b,4.)))
    y = np.zeros_like(b)
    z = np.zeros_like(b)
    rows = []
    for step in range(241):
        # Analytic unloaded torsion trajectory, no partner torque in this coordinate.
        x = np.pi+np.arctan(np.tan(7*np.pi/12)*np.exp(-1.3*step*dt)) if release else 0.
        g = float(np.cos(x)**2) if release else 0.
        c = np.column_stack((np.full_like(b,float(not release)),g*np.sin(y),g*np.sin(z),
                             1-.5*(y-z)**2))
        lam = w*np.log(i0(k))
        if step%10==0 and step//10 in SAMPLES:
            f = (lam*c - w*k**2/6).sum(axis=1) - .65*np.sin(x)**2 - pin*(1-np.cos(z))
            rows.append(np.column_stack((np.full_like(b,x),y,z,k,f)))
        if step==240:
            break
        tension = lam[:,3]*(y-z)
        dy = g*lam[:,1]*np.cos(y)-tension
        dz = speed*(g*lam[:,2]*np.cos(z)+tension-pin*np.sin(z))
        y,z = y+dt*dy,z+dt*dz
        if law!="fixed":
            alignment = np.array([1.,0.,0.,1.]) if law=="replay" else c
            k = k + dt*.5*(alignment*i1(k)/i0(k)-k/3)
    result = np.stack(rows,axis=1)
    if not (np.isfinite(result).all() and result[:,:,3:7].min()>0):
        raise ValueError("projection domain")
    return result


def predict(rows):
    if not all(set(r)=={"b","seed","readings"} for r in rows):
        raise ValueError("information boundary")
    b, seed = (np.asarray([r[k] for r in rows]) for k in ("b","seed"))
    trace = np.asarray([r["readings"] for r in rows])
    p,v = identify(trace)
    out = {}
    for mode in ("living","fixed","replay","rounded","blind"):
        if mode=="blind":
            a,u = np.full_like(b,.12),np.full_like(b,.2)
        elif mode=="rounded":
            a,u = identify(np.round(trace,6))
        else:
            a,u = p,v
        law = mode if mode in ("fixed","replay") else "living"
        keep,open_ = [project(b,seed,a,u,law,r) for r in (False,True)]
        gain = open_[:,:,-1]-keep[:,:,-1]
        canon = np.stack([composite(q[:,-1],b) for q in (keep,open_)],axis=1)
        product_gain = canon[:,1,0]-canon[:,0,0]
        out[mode] = dict(pin=a,speed=u,keep=keep,release=open_,gains=gain,
                         product=canon,choice=gain[:,-1]>TIE,
                         product_choice=product_gain>TIE)
    return out


def altered(rows,partners,sham):
    # The experimenter substitutes either the common prefix or the returning
    # suffix. The projector does not receive pair identities.
    altered_rows = []
    for r,j in zip(rows,partners,strict=True):
        own,other = r["readings"],rows[j]["readings"]
        readings = other[:2]+own[2:] if sham else own[:2]+other[2:]
        altered_rows.append(dict(r,readings=readings))
    return altered_rows


def intervention(rows):
    # Same sensory interface and full calculation as the main method.
    b,seed = (np.asarray([r[k] for r in rows]) for k in ("b","seed"))
    pin,v = identify(np.asarray([r["readings"] for r in rows]))
    stay,leave = [project(b,seed,pin,v,"living",r) for r in (False,True)]
    gain = leave[:,:,-1]-stay[:,:,-1]
    return dict(pin=pin,speed=v,keep=stay,release=leave,gains=gain,choice=gain[:,-1]>TIE)
