// On a fixed backbone, cache every possible pair of conformers once.
// Only groups incident to a proposed move can change their exchange cost.
#include "tip_pair.hpp"
#include <cstring>

namespace tips {
using elastic::Vec;
using Indices = std::vector<int>;
struct Contact { int g,h; double free; };
struct Cell {
    double clash, correction, bonus;
    std::vector<Contact> contacts;
    void apply(Vec& remaining) const {
        for (auto c:contacts) {
            remaining[c.g] *= c.free;
            remaining[c.h] *= c.free;
        }
    }
};
struct Edge {
    int i,j,width;
    std::vector<Cell> table;
    const Cell& get(const Indices& state) const { return table[state[i]*width+state[j]]; }
};
struct Move {
    int i,j;
    Indices incident, other, groups;
};
struct Match { double correction=0., bonus=0.; Indices pairs; };

// Enumerate eligible matchings including the empty one. Each S has valence one.
void match(const std::vector<Edge>& edges, const Indices& candidates, const Indices& state,
           size_t offset, Match& work, Match& best) {
    if (work.correction+work.bonus < best.correction+best.bonus) best = work;
    for (size_t k=offset;k<candidates.size();++k) {
        const Edge& edge = edges[candidates[k]];
        const Cell& c = edge.get(state);
        if (c.bonus==0.) continue;
        auto& p = work.pairs;
        if (std::find(p.begin(),p.end(),edge.i)!=p.end() ||
            std::find(p.begin(),p.end(),edge.j)!=p.end()) continue;
        Match next = work;
        next.pairs.insert(next.pairs.end(),{edge.i,edge.j});
        next.correction += c.correction;
        next.bonus += c.bonus;
        match(edges,candidates,state,k+1,next,best);
    }
}

struct Packing {
    int n;
    const int* aa;
    const double* burial;
    Indices state, counts, active, candidates;
    Vec remaining,rest,k,logs;
    std::vector<Edge> edges;
    std::vector<Move> moves;
    std::vector<Row> frames;
    double clash=0., polar=0., lag=0.;
    Match bonds;
    // Diagnostic only. Keep exchange credit, CLR and finite-field lag intact.
    bool omit_polar=false;

    Packing(int size,const int* ids,const double* data,const double* xyz,const double* b,
            const int* phases,int start,bool heavy,bool linked):
        n(size),aa(ids),burial(b),state(n),counts(n),remaining(3*n),rest(3*n),
        k(3*n,elastic::optimal_k(.88)),logs(3*n),frames(n) {
        elastic::Contacts proxy(n,aa,data,elastic::FREE);
        std::vector<std::vector<Body>> bodies(n);
        for (int g=0;g<3*n;++g) if (b[g]>=0.) active.push_back(g);
        for (int i=0;i<n;++i) {
            Row& row = frames[i];
            for (int j=0;j<8;++j) {
                const double* v = xyz+24*i+3*j;
                row[j] = {v[0],v[1],v[2]};
            }
            counts[i] = heavy ? states(aa[i]) : (proxy.reach[i]>0. ? 12 : 1);
            state[i] = heavy ? (4*start)%counts[i] : phases[i];
            if (state[i]<0 || state[i]>=counts[i]) throw std::invalid_argument("initial pose");
            for (int s=0;s<counts[i];++s) {
                std::vector<Atom> atoms;
                if (heavy) atoms = build(row,aa[i],s);
                else row[TIP] = tip_at(row,proxy.reach[i],s);
                bodies[i].push_back(body(row,i,aa[i],atoms,proxy.lists[i].atoms,heavy));
            }
        }
        for (int i=0;i<n;++i) for (int j=i+1;j<n;++j) {
            Edge edge{i,j,counts[j],{}};
            bool keep=false, potential=false;
            edge.table.reserve(counts[i]*counts[j]);
            for (const auto& a:bodies[i]) for (const auto& b2:bodies[j]) {
                auto p = measure(a,b2);
                Cell c{p.clash,p.linked_clash-p.clash,p.bridge,{}};
                for (int u=0;u<3;++u) for (int v=0;v<3;++v)
                    if (p.h[u][v]>0.) c.contacts.push_back({3*i+u,3*j+v,1.-p.h[u][v]});
                potential |= p.bridge<0.;
                keep |= p.clash>0. || !c.contacts.empty();
                edge.table.push_back(std::move(c));
            }
            if (linked && potential) candidates.push_back(static_cast<int>(edges.size()));
            if (keep || potential) edges.push_back(std::move(edge));
        }
        for (int i=0;i<n;++i) if (counts[i]>1) move(i,-1);
        for (int i=0;i<n;++i) if (aa[i]==1)
            for (int j=i+4;j<n;++j) if (aa[j]==1) move(i,j);
    }

    void move(int i,int j) {
        Move m{i,j,{},{},{}};
        std::vector<bool> touched(3*n);
        for (int e=0;e<int(edges.size());++e) {
            const auto& a = edges[e];
            if (a.i!=i && a.j!=i && a.i!=j && a.j!=j) { m.other.push_back(e); continue; }
            m.incident.push_back(e);
            for (auto& c:a.table) for (auto h:c.contacts) touched[h.g]=touched[h.h]=true;
        }
        for (int g:active) if (touched[g]) m.groups.push_back(g);
        moves.push_back(std::move(m));
    }

    Match pairing() const {
        Match empty,best;
        if (!candidates.empty()) match(edges,candidates,state,0,empty,best);
        return best;
    }

    double credit(int g) const { return std::min(burial[g],1.-remaining[g]); }
    double full() {
        std::fill(remaining.begin(),remaining.end(),1.);
        bonds = pairing();
        clash = bonds.correction;
        for (const auto& e:edges) {
            auto& c = e.get(state);
            c.apply(remaining);
            clash += c.clash;
        }
        polar = lag = 0.;
        for (int g:active) {
            logs[g] = elastic::bessel(k[g]).log_i0;
            const double a = credit(g);
            if (!omit_polar) polar += 1.60*(burial[g]-a);
            lag += 1.60*(k[g]*k[g]/6.-a*logs[g]-elastic::minimum(a));
        }
        return clash+bonds.bonus+polar+lag;
    }
    void turn(const Move& m,int sweep) {
        std::fill(rest.begin(),rest.end(),1.);
        for (int e:m.other) edges[e].get(state).apply(rest);
        auto local = [&] {
            for (int g:m.groups) remaining[g]=rest[g];
            double cost=0.;
            for (int e:m.incident) {
                const Cell& c = edges[e].get(state);
                c.apply(remaining);
                cost += c.clash;
            }
            if (aa[m.i]==1 && !candidates.empty()) {
                Match result = pairing();
                cost += result.correction+result.bonus;
            }
            for (int g:m.groups) {
                const double a = credit(g);
                cost -= 1.60*(a*((omit_polar ? 0. : 1.)+logs[g])+elastic::minimum(a));
            }
            return cost;
        };
        const int i=m.i, j=m.j;
        int left=state[i], right=j<0 ? -1 : state[j];
        double best=local();
        // Twelve proposal slots. Repeated single states are evaluated once.
        // For two Cys, cover the Cartesian grid in successive cyclic diagonals.
        const int limit = j<0 ? counts[i] : std::min(12,counts[i]*counts[j]);
        for (int s=0;s<limit;++s) {
            state[i]=s%counts[i];
            if (j>=0) state[j]=(s/counts[i]+state[i]+sweep)%counts[j];
            const double value=local();
            if (value<best-1.e-11) {
                best=value; left=state[i]; if (j>=0) right=state[j];
            }
        }
        state[i]=left;
        if (j>=0) state[j]=right;
    }

    int run(bool living,double* trace) {
        trace[0]=full();
        for (int s=0;s<32;++s) {
            if (s%2) for (auto m=moves.rbegin();m!=moves.rend();++m) turn(*m,s);
            else for (const auto& m:moves) turn(m,s);
            trace[2*s+1]=full();
            if (living) for (int g:active) {
                k[g]+=credit(g)*elastic::bessel(k[g]).response-k[g]/3.;
                if (!(k[g]>=0. && k[g]<=3.)) return 100+s;
            }
            trace[2*s+2]=full();
            if (trace[2*s+2]>trace[2*s+1]+1.e-8 || trace[2*s+1]>trace[2*s]+1.e-8)
                return 200+s;
        }
        return 0;
    }
};
} // namespace tips

extern "C" int tip_run(int n,const int* aa,const double* data,const double* xyz,const double* b,
                       const int* phases,int start,int heavy,int living,int linked,
                       double* values,int* state,double* positions,char* names,double* field,
                       int* partner,double* trace) {
    try {
        tips::Packing p(n,aa,data,xyz,b,phases,start,heavy,linked);
        int code = p.run(living,trace);
        if (code) return code;
        values[0]=p.clash; values[1]=p.polar; values[2]=p.bonds.bonus; values[3]=p.lag;
        for (int i=0;i<n;++i) {
            state[i]=p.state[i];
            if (!heavy) continue;
            int slot=10*i;
            auto atoms=tips::build(p.frames[i],aa[i],state[i]);
            if (atoms.size()>10) return 301;
            for (const auto& a:atoms) {
                if (a.name.size()>=5) return 302;
                std::memcpy(names+5*slot,a.name.c_str(),a.name.size()+1);
                double* v=positions+3*slot++;
                v[0]=a.pos.x; v[1]=a.pos.y; v[2]=a.pos.z;
            }
        }
        for (int g:p.active) {
            field[2*g]=1.-p.remaining[g];
            field[2*g+1]=p.k[g];
        }
        auto& ids=p.bonds.pairs;
        for (size_t j=0;j<ids.size();j+=2) partner[ids[j]]=ids[j+1];
        return 0;
    } catch (const std::exception&) { return 400; }
}
