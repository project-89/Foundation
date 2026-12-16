// Synthetic coordinates only. Compile with c++ -std=c++17 Tools/test_tip_builder.cpp
#include "tip_builder.hpp"
#include <algorithm>
#include <iostream>
#include <limits>
#include <map>
#include <sstream>

namespace {
using elastic_chain::rad;
using Sites = std::map<std::string,V>;
struct Spec {
    char aa;
    int states;
    const char* labels;
    const char* bonds; // Additional to CA-CB, as pairs of names.
};

const Spec specs[] = {
    {'A',1,"CB",""},
    {'C',3,"CB SG","CB SG"},
    {'D',9,"CB CG OD1 OD2","CB CG CG OD1 CG OD2"},
    {'E',9,"CB CG CD OE1 OE2","CB CG CG CD CD OE1 CD OE2"},
    {'F',9,"CB CG CD1 CD2 CE1 CE2 CZ","CB CG CG CD1 CG CD2 CD1 CE1 CD2 CE2 CE1 CZ CE2 CZ"},
    {'G',1,"",""},
    {'H',12,"CB CG ND1 CD2 CE1 NE2","CB CG CG ND1 CG CD2 ND1 CE1 CD2 NE2 CE1 NE2"},
    {'I',9,"CB CG1 CG2 CD1","CB CG1 CB CG2 CG1 CD1"},
    {'K',9,"CB CG CD CE NZ","CB CG CG CD CD CE CE NZ"},
    {'L',9,"CB CG CD1 CD2","CB CG CG CD1 CG CD2"},
    {'M',9,"CB CG SD CE","CB CG CG SD SD CE"},
    {'N',12,"CB CG OD1 ND2","CB CG CG OD1 CG ND2"},
    {'P',2,"CB CG CD","CB CG CG CD CD N"},
    {'Q',9,"CB CG CD OE1 NE2","CB CG CG CD CD OE1 CD NE2"},
    {'R',9,"CB CG CD NE CZ NH1 NH2","CB CG CG CD CD NE NE CZ CZ NH1 CZ NH2"},
    {'S',3,"CB OG","CB OG"},
    {'T',3,"CB OG1 CG2","CB OG1 CB CG2"},
    {'V',3,"CB CG1 CG2","CB CG1 CB CG2"},
    {'W',12,"CB CG CD1 CD2 NE1 CE2 CE3 CZ2 CZ3 CH2",
            "CB CG CG CD1 CG CD2 CD1 NE1 NE1 CE2 CD2 CE2 CD2 CE3 CE2 CZ2 CE3 CZ3 CZ2 CH2 CZ3 CH2"},
    {'Y',9,"CB CG CD1 CD2 CE1 CE2 CZ OH","CB CG CG CD1 CG CD2 CD1 CE1 CD2 CE2 CE1 CZ CE2 CZ CZ OH"}
};

void check(bool passed, const std::string& message) {
    if (!passed) throw std::runtime_error(message);
}

Row backbone(double length, double angle) {
    Row row{};
    row[NIT] = {length,0,0};
    row[CAR] = {1.525*std::cos(angle*rad),1.525*std::sin(angle*rad),0};
    row[OXY] = {-.9,2.1,1.};
    return row;
}

// Non-axis-aligned rotation and translation.
V move_point(V x) {
    const V u = unit({2,-3,6});
    return .6*x + .8*cross(u,x) + .4*dot(x,u)*u + V{4,-7,2};
}

void bonds(const Spec& spec, const Sites& p) {
    std::map<std::string,std::vector<std::string>> neighbors;
    auto bond = [&](std::string a, std::string b) {
        const double d = norm(p.at(a)-p.at(b));
        const bool sulfur = a[0]=='S' || b[0]=='S';
        const bool carbon = a[0]=='C' && b[0]=='C';
        check(sulfur ? (1.75<d && d<1.85) : ((carbon ? 1.34 : 1.21)<d && d<1.56),
              "bond length " + a + "-" + b);
        neighbors[a].push_back(b);
        neighbors[b].push_back(a);
    };
    bond("N","CA");
    bond("CA","C");
    if (spec.aa!='G') bond("CA","CB");
    std::istringstream extra(spec.bonds);
    std::string left, right;
    while (extra >> left >> right) bond(left,right);
    for (const auto& [name,point] : p) {
        const auto& adj = neighbors.at(name);
        for (const auto& [other,q] : p) {
            if (other<=name || std::find(adj.begin(),adj.end(),other)!=adj.end()) continue;
            check(norm(point-q)>2.0,"unexpected short contact " + name + "-" + other);
        }
        for (const auto& a : adj) for (const auto& b : adj) if (a<b) {
            const double angle = std::acos(dot(unit(p.at(a)-point),unit(p.at(b)-point)))/rad;
            check(angle>97 && angle<134,"bond angle " + a + "-" + name + "-" + b);
        }
    }
}

double handedness(V center, V x, V y, V z) {
    return dot(cross(x-center,y-center),z-center);
}

void check_torsion(V a, V b, V c, V d, double degrees) {
    const V axis = unit(c-b), n1 = cross(b-a,c-b), n2 = cross(c-b,d-c);
    const double measured = std::atan2(dot(cross(n1,n2),axis),dot(n1,n2))/rad;
    check(std::abs(std::remainder(measured-degrees,360.))<1.e-9,"torsion");
}

void shapes(char aa, int state, const Sites& p, const std::vector<tips::Atom>& side) {
    if (aa=='G') return;
    const V a = p.at("CA"), b = p.at("CB"), n = p.at("N");
    check(handedness(a,n,p.at("C"),b)>1. && std::abs(norm(b-a)-1.53)<1.e-12,"alpha center");
    if (aa=='A') return;
    const V g = side.at(1).pos;
    constexpr double staggered[] = {-60,60,180};
    check_torsion(n,a,b,g,aa=='P' ? (state ? 30 : -30) : staggered[state%3]);
    if (aa=='P') {
        check(std::abs(norm(p.at("CD")-n)-1.47)<1.e-12,"proline closure");
        check(handedness(b,a,g,p.at("CD"))*(state ? 1 : -1)>0,"proline pucker");
        return;
    }
    if (aa=='I' || aa=='T') check(handedness(b,a,g,p.at("CG2"))>1.,"Ile/Thr beta center");
    if (aa=='V') check(handedness(b,a,g,p.at("CG2"))< -1.,"Val numbering");
    if (aa=='L') check(handedness(g,b,p.at("CD1"),p.at("CD2"))< -1.,"Leu numbering");
    if (side.size()<4) return;
    const int j = state/3;
    const bool aromatic = aa=='H' || aa=='W' || aa=='F' || aa=='Y';
    const bool planar = aromatic || aa=='N' || aa=='D';
    const V d = side[aa=='I' ? 3 : 2].pos;
    if (aa=='H' || aa=='W' || aa=='N') check_torsion(a,b,g,d,-90+90*j);
    else if (aa=='D') check_torsion(a,b,g,d,-60+60*j);
    else if (aromatic) check_torsion(a,b,g,d,-30+60*j);
    else check_torsion(a,b,g,d,staggered[j]);
    if (planar) for (const auto& atom : side)
        check(std::abs(handedness(g,b,d,atom.pos))<1.e-10,"planarity " + atom.name);
    if (aa=='Q' || aa=='E') {
        check_torsion(b,g,d,p.at("OE1"),90);
        check(std::abs(handedness(d,g,p.at("OE1"),side.back().pos))<1.e-10,"end plane");
    }
    if (aa=='R') {
        check_torsion(d,p.at("NE"),p.at("CZ"),p.at("NH1"),0);
        check_torsion(d,p.at("NE"),p.at("CZ"),p.at("NH2"),180);
    }
}

int exercise(const Row& bb) {
    Row moved = bb;
    for (V& v : moved) v = move_point(v);
    const double bad = std::numeric_limits<double>::quiet_NaN();
    for (int i=OXY; i<8; ++i) moved[i] = {bad,bad,bad};
    int count = 0;
    for (int i=0; i<20; ++i) {
        const auto& spec = specs[i];
        check(tips::states(i)==spec.states,"state count");
        for (int j=0; j<spec.states; ++j) {
            const auto atoms = tips::build(bb,i,j), transformed = tips::build(moved,i,j);
            check(atoms.size()==transformed.size(),"frame changed inventory");
            Sites p{{"CA",bb[CA]},{"N",bb[NIT]},{"C",bb[CAR]}};
            std::istringstream labels(spec.labels);
            std::string name;
            for (size_t k=0; k<atoms.size(); ++k) {
                const auto& atom = atoms[k];
                check((labels>>name) && name==atom.name && name==transformed[k].name,"atom order");
                check(p.emplace(name,atom.pos).second,"repeated atom name");
                check(norm(move_point(atom.pos)-transformed[k].pos)<1.e-11,"frame covariance");
            }
            check(!(labels>>name),"missing atom");
            bonds(spec,p);
            shapes(spec.aa,j,p,atoms);
            ++count;
        }
    }
    return count;
}
} // namespace

int main() {
    int count = 0;
    for (const auto& bb : {backbone(1.458,111.2),backbone(1.42,108.),backbone(1.50,115.)})
        count += exercise(bb);
    std::cout << "tip geometry passed, " << count << " synthetic conformations and rigid motions\n";
}
