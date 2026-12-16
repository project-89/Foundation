#include "fit_relax.cpp"

// The archive supplies initial environmental energies. Ladder inputs have
// none, so evaluate the same equilibrium terms on the supplied coordinates.
// The coarse sterics, sulfur and hydrogen deficit are explicitly discarded.
extern "C" int funnel_offset(int n,const int* aa,const double* data,const double* xyz,
                             const double* spring,const double* angles,double* out) {
    using namespace elastic;
    try {
        const double high=optimal_k(.88);
        water::Solver model(n,aa,data,angles+3*n-2,spring,2,high,1,true);
        for (auto& row:model.x) for (auto& v:row) {
            v={xyz[0],xyz[1],xyz[2]};
            xyz+=3;
        }
        model.delta.assign(angles,angles+model.m);
        model.evaluate<false>(model.delta);
        model.measure(false);
        double z[8+KINDS]{};
        model.score(high,false,z);
        out[0]=z[4]; out[1]=z[5]; out[2]=z[6];
        out[3]=z[8+HB]; out[4]=z[8+SALT];
        out[5]=z[8+NONPOLAR]+model.cap;
        out[6]=z[8+DIRECTIONAL]; out[7]=z[8+OPPOSITE]; out[8]=z[8+LIKE];
        return model.ok && z[8+MISMATCH]==0. ? 0 : 1;
    } catch (const std::exception&) { return 2; }
}
