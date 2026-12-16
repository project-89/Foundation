"""Finite differences on both sides of the gate, away from benchmark starts."""
import numpy as np

from recombination_physics import derivative
from recombination_project import composite


def check_gradient():
    test = np.array([[.61,-.32,.18,1.3,.4,.7,1.95],[2.1,.51,.17,1.16,.33,1.7,.42]])
    params = tuple(np.array(x) for x in ([1.75,1.33],[.09,.43],[.7,.25]))
    force,_ = derivative(test,params)
    b,_,v = params
    metric = np.array([np.ones(2),np.ones(2),1/v,np.full(2,2.),1.5*b,.5*b,np.full(2,8.)]).T
    fd = np.stack([(derivative(test+x,params)[1]-derivative(test-x,params)[1])/(2.e-6)
                   for x in np.eye(7)*1.e-6],axis=1)
    error = float(np.max(abs(force*metric-fd)))
    m = composite(test,b)
    if not (error<2.e-8 and np.allclose(m[:,0],m[:,1]*m[:,2],atol=1.e-13,rtol=0)):
        raise ValueError("contact force or product")
    return error


if __name__=="__main__":
    print("Largest coordinate derivative error",check_gradient())
