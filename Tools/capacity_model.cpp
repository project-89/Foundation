// Geometry-coordinated CliffordCLR protein-folding solver (Rung 31).
// Includes response_model.cpp unchanged so all prior controls and parity checks
// remain intact. No native coordinates, contacts, labels, or neural models.
#include "response_model.cpp"
#include <cmath>
#include <limits>
#include <stdexcept>
#include <vector>

namespace cap {

using elastic::Vec;
using tips::Indices;
using tips::Edge;
using tips::Move;
using tips::Match;
using tips::Cell;

enum Law {
    LAW_R6_LAG = 0,
    LAW_R6_OMIT = 1,
    LAW_REFF_LAG = 2,
    LAW_REFF_CLR = 3,
    LAW_REFF_EQ = 4,
    LAW_BLIND_COMP = 5
};

constexpr double WEIGHT = 1.60;
constexpr double TWO_PI = 6.283185307179586476925286766559;

// High-precision log I0(k) and R0(k) = I1(k)/I0(k) for all k >= 0.
// Power series for k <= 30 (zero overflow, I0(30) ~ 7.82e11), 10-term Hankel asymptotic for k > 30.
inline elastic::Bessel bessel(double k) {
    if (!(k >= 0. && std::isfinite(k))) throw std::domain_error("bessel domain");
    if (k == 0.) return {0., 0.};
    if (k <= 30.) {
        const double z = 0.25 * k * k;
        double term = 1., i0 = 1., ih = 1.;
        for (int m = 1; m <= 128; ++m) {
            term *= z / (double(m) * double(m));
            i0 += term;
            ih += term / double(m + 1);
            if (term <= 1.e-18 * i0) break;
        }
        return {std::log(i0), 0.5 * k * ih / i0};
    }
    double s0 = 1., s1 = 1., t0 = 1., t1 = 1.;
    for (int m = 1; m <= 10; ++m) {
        const double odd = double(2 * m - 1);
        const double odd2 = odd * odd;
        const double denom = double(m) * 8. * k;
        t0 *= odd2 / denom;
        t1 *= (odd2 - 4.) / denom;
        s0 += t0;
        s1 += t1;
    }
    const double log_i0 = k - 0.5 * std::log(TWO_PI * k) + std::log(s0);
    return {log_i0, s1 / s0};
}

// Unique nonnegative minimizer of V(K, c, r) = K^2/r - c log I0(K).
// Bracket [0, c*r/2] is exact because R0(K) < 1 for all K >= 0.
inline double optimal_k(double c, double r) {
    if (!(r > 0. && std::isfinite(r) && std::isfinite(c)))
        throw std::domain_error("optimal_k domain");
    if (c <= 0. || c * r <= 4.) return 0.;
    double lo = 0., hi = 0.5 * c * r;
    for (int it = 0; it < 64; ++it) {
        const double mid = 0.5 * (lo + hi);
        if (c * bessel(mid).response > 2. * mid / r) lo = mid;
        else hi = mid;
    }
    return 0.5 * (lo + hi);
}

inline double minimum(double c, double r) {
    if (c <= 0. || c * r <= 4.) return 0.;
    const double k = optimal_k(c, r);
    return k * k / r - c * bessel(k).log_i0;
}

inline double eff_r(int law, double r_geom) {
    return (law == LAW_R6_LAG || law == LAW_R6_OMIT) ? 6.0 : r_geom;
}

// Per-site energy decomposition (all scaled by WEIGHT = 1.60).
struct SiteTerms {
    double polar;   // explicit desolvation deficit 1.60 * (B - c) [0 for omit]
    double v_eq;    // equilibrium CLR binding reward (<= 0) or blind compaction
    double lag;     // transient excess 1.60 * (V(K, c, r) - V_min(c, r)) >= 0
    double search;  // total active search objective = polar + v_eq + lag
};

inline SiteTerms site_terms(int law, double b, double r_geom, double I, double k,
                            double log_k, double alpha) {
    const double r = eff_r(law, r_geom);
    const double c = std::min(b, I);
    const double polar = (law == LAW_R6_OMIT) ? 0. : WEIGHT * (b - c);
    if (law == LAW_REFF_EQ) {
        const double v_eq = WEIGHT * minimum(c, r);
        return {polar, v_eq, 0., polar + v_eq};
    }
    const double v_k = k * k / r - c * log_k;
    const double v_min_c = minimum(c, r);
    const double lag = WEIGHT * (v_k - v_min_c);
    if (law == LAW_REFF_CLR) {
        const double v_eq = WEIGHT * v_min_c;
        return {polar, v_eq, lag, polar + WEIGHT * v_k};
    }
    if (law == LAW_BLIND_COMP) {
        const double v_eq = WEIGHT * alpha * minimum(b, r);
        return {polar, v_eq, lag, polar + v_eq + lag};
    }
    // LAW_R6_LAG, LAW_R6_OMIT, LAW_REFF_LAG
    return {polar, 0., lag, polar + lag};
}

// Extended shell calculator: bit-identical burial/hydrophobic/shielding to
// shell::Calculator, plus phase-averaged raw 3D neighbor sum s[g] and
// total geometric coordination r[g] = n_local(i) + s[g] (>= 2 for n >= 3).
struct ShellState {
    Vec b, s, r;
    double burial, shielded;
};

class ShellCalc {
    Vec zeros;
    water::Solver model;
    std::vector<exchange::Group> sites;

    double neighbor_sum(exchange::Group site) const {
        const V point = model.x[site.i][site.slot];
        double sum = 0.;
        for (int j = 0; j < model.n; ++j) if (std::abs(j - site.i) >= 3) {
            const V d = model.x[j][CA] - point;
            const double r2 = dot(d, d);
            if (r2 < 10.5 * 10.5) sum += exchange::fall(std::sqrt(r2), 5.5, 10.5).value;
        }
        return sum;
    }

public:
    ShellCalc(int n, const int* aa, const double* data)
        : zeros(3 * n), model(n, aa, data, zeros.data(), zeros.data(), 2,
                               elastic::optimal_k(.88), 1, true),
          sites(exchange::groups(model, true)) {}

    ShellState operator()(const Chain& x) {
        if (int(x.size()) != model.n) throw std::invalid_argument("shell length");
        model.x = x;
        for (int i = 0; i < model.n; ++i) {
            Row& p = model.x[i];
            const V ray = elastic_chain::beta_ray(p, i == 0);
            p[SC] = p[CA] + ray * model.lengths[i];
            p[CB] = p[CA] + (i == 0 ? unit(ray) : ray) * 1.53;
        }
        model.environment();
        ShellState result{Vec(3 * model.n, -1.), Vec(3 * model.n, -1.), Vec(3 * model.n, -1.),
                          model.envt.burial, 0.};
        for (int phase : {2, 6, 10}) {
            for (int i = 0; i < model.n; ++i)
                model.x[i][TIP] = tip_at(model.x[i], model.reach[i], phase);
            for (auto site : sites) {
                const int g = 3 * site.i + (site.slot == HYD ? 0 : site.slot == OXY ? 1 : 2);
                if (site.slot != TIP) {
                    if (phase == 2) {
                        const double sum = neighbor_sum(site);
                        result.s[g] = sum;
                        result.b[g] = sum / (6. + sum);
                    }
                } else {
                    if (phase == 2) { result.b[g] = 0.; result.s[g] = 0.; }
                    const double sum = neighbor_sum(site);
                    result.s[g] += sum / 3.;
                    result.b[g] += (sum / (6. + sum)) / 3.;
                }
            }
            for (const auto& link : model.links) if (link.kind == elastic::NONPOLAR) {
                const int e = link.index;
                model.c[e] = elastic::alignment<false>(model.x, link, model.coop[e], model.slope[e]).c;
            }
            model.measure(false);
            double pair = 0.;
            for (double z : model.loads) pair -= z;
            result.shielded += (pair + model.cap) / 3.;
        }
        for (int g = 0; g < 3 * model.n; ++g) {
            if (result.b[g] >= 0.) {
                const int i = g / 3;
                const int n_local = std::min(2, i) + std::min(2, model.n - 1 - i);
                result.r[g] = double(n_local) + result.s[g];
            }
        }
        return result;
    }
};

// Self-contained heavy-atom packing + variable-r CliffordCLR trial engine.
struct Trial {
    int n;
    const int* aa;
    const double *data, *spring;
    int rule, law;
    double alpha;
    Vec angles, initial, burial, coord;
    double ref;
    double background_change = 0.;
    std::unique_ptr<tips::Packing> p;
    double v_eq = 0.;

    Trial(int size, const int* ids, const double* params, const double* xyz,
          const double* b_init, const double* r_init, const double* stiff,
          const double* torsions, int start, int gated, int law_id, double blind_alpha)
        : n(size), aa(ids), data(params), spring(stiff), rule(gated), law(law_id),
          alpha(blind_alpha), angles(torsions, torsions + 6 * n - 2), initial(angles),
          burial(b_init, b_init + 3 * n), coord(r_init, r_init + 3 * n),
          ref(fit::internal(aa, spring, angles)),
          p(new tips::Packing(n, aa, data, xyz, burial.data(), nullptr, start, true, false)) {
        if (rule) fit::restrict_grid(*p, rule);
        p->omit_polar = (law == LAW_R6_OMIT);
        const double k0 = optimal_k(.88, 6.);
        std::fill(p->k.begin(), p->k.end(), k0);
    }

    double change() const { return fit::internal(aa, spring, angles) - ref; }

    double full_packing() {
        auto& pk = *p;
        std::fill(pk.remaining.begin(), pk.remaining.end(), 1.);
        pk.bonds = pk.pairing();
        pk.clash = pk.bonds.correction;
        for (const auto& e : pk.edges) {
            const auto& c = e.get(pk.state);
            c.apply(pk.remaining);
            pk.clash += c.clash;
        }
        pk.polar = pk.lag = v_eq = 0.;
        for (int g : pk.active) {
            if (law == LAW_REFF_EQ) {
                const double c = std::min(burial[g], 1. - pk.remaining[g]);
                pk.k[g] = optimal_k(c, eff_r(law, coord[g]));
            }
            pk.logs[g] = bessel(pk.k[g]).log_i0;
            const auto st = site_terms(law, burial[g], coord[g], 1. - pk.remaining[g],
                                       pk.k[g], pk.logs[g], alpha);
            pk.polar += st.polar;
            v_eq += st.v_eq;
            pk.lag += st.lag;
        }
        return pk.clash + pk.bonds.bonus + pk.polar + v_eq + pk.lag;
    }

    double energy() { return full_packing() + change() + background_change; }

    void warm_init() {
        full_packing();
        auto& pk = *p;
        for (int w = 0; w < 8; ++w) {
            for (int g : pk.active) {
                const double c = std::min(burial[g], 1. - pk.remaining[g]);
                double& k = pk.k[g];
                k += c * bessel(k).response - k / 3.;
                if (!(k >= 0. && std::isfinite(k))) throw std::domain_error("warm K");
            }
        }
        full_packing();
    }

    // Rotamer coordinate sweep using the exact active search objective of `law`.
    void turn(const Move& m, int sweep) {
        auto& pk = *p;
        std::fill(pk.rest.begin(), pk.rest.end(), 1.);
        for (int e : m.other) pk.edges[e].get(pk.state).apply(pk.rest);
        auto local = [&] {
            for (int g : m.groups) pk.remaining[g] = pk.rest[g];
            double cost = 0.;
            for (int e : m.incident) {
                const Cell& c = pk.edges[e].get(pk.state);
                c.apply(pk.remaining);
                cost += c.clash;
            }
            if (aa[m.i] == 1 && !pk.candidates.empty()) {
                Match result = pk.pairing();
                cost += result.correction + result.bonus;
            }
            for (int g : m.groups) {
                const double b = burial[g];
                const double r = eff_r(law, coord[g]);
                const double c = std::min(b, 1. - pk.remaining[g]);
                if (law == LAW_REFF_CLR) {
                    cost -= WEIGHT * c * (1. + pk.logs[g]);
                } else if (law == LAW_REFF_EQ) {
                    cost += WEIGHT * (-c + minimum(c, r));
                } else if (law == LAW_R6_OMIT) {
                    cost -= WEIGHT * (c * pk.logs[g] + minimum(c, 6.));
                } else {
                    // LAW_R6_LAG, LAW_REFF_LAG, LAW_BLIND_COMP (v_eq(b, r) independent of I)
                    cost -= WEIGHT * (c * (1. + pk.logs[g]) + minimum(c, r));
                }
            }
            return cost;
        };
        const int i = m.i, j = m.j;
        int left = pk.state[i], right = j < 0 ? -1 : pk.state[j];
        double best = local();
        const int limit = j < 0 ? pk.counts[i] : std::min(12, pk.counts[i] * pk.counts[j]);
        for (int s = 0; s < limit; ++s) {
            pk.state[i] = s % pk.counts[i];
            if (j >= 0) pk.state[j] = (s / pk.counts[i] + pk.state[i] + sweep) % pk.counts[j];
            const double value = local();
            if (value < best - 1.e-11) {
                best = value;
                left = pk.state[i];
                if (j >= 0) right = pk.state[j];
            }
        }
        pk.state[i] = left;
        if (j >= 0) pk.state[j] = right;
    }

    // Contact Cartesian gradient holding shell (B, r) and K fixed.
    Chain contact_gradient() const {
        const auto& pk = *p;
        auto poses = fit::current(pk, pk.frames);
        Vec adj(3 * n);
        for (int g : pk.active) {
            const double e = 1. - pk.remaining[g];
            if (e < burial[g]) {
                const double r = eff_r(law, coord[g]);
                double dc = 0.;
                if (law == LAW_REFF_CLR) {
                    dc = -WEIGHT * (1. + pk.logs[g]);
                } else if (law == LAW_REFF_EQ) {
                    dc = -WEIGHT * (1. + bessel(optimal_k(e, r)).log_i0);
                } else if (law == LAW_R6_OMIT) {
                    dc = -WEIGHT * (pk.logs[g] - bessel(optimal_k(e, 6.)).log_i0);
                } else {
                    dc = -WEIGHT * (1. + pk.logs[g] - bessel(optimal_k(e, r)).log_i0);
                }
                adj[g] = dc * pk.remaining[g];
            }
        }
        std::vector<std::vector<fit::Adj>> neighbors(n);
        for (const auto& edge : pk.edges) {
            const auto& c = edge.get(pk.state);
            if (c.clash == 0. && c.contacts.empty()) continue;
            fit::Adj w{edge.i, edge.j, {}};
            for (auto h : c.contacts) if (h.free > 1.e-12)
                w.weights[h.g % 3][h.h % 3] = (adj[h.g] + adj[h.h]) / h.free;
            neighbors[w.i].push_back(w);
            neighbors[w.j].push_back(w);
        }
        Chain result(n);
        constexpr double eps = 1.e-5;
        for (int i = 0; i < n; ++i) {
            auto local = [&](int k_atom, V v) {
                Row row = pk.frames[i];
                row[k_atom] += v;
                auto r_pose = fit::pose(row, i, aa[i], pk.state[i]);
                double cost = 0.;
                for (const auto& w : neighbors[i]) {
                    auto d = w.i == i ? fit::pair(r_pose, poses[w.j], rule)
                                      : fit::pair(poses[w.i], r_pose, rule);
                    cost += d.clash;
                    for (int u = 0; u < 3; ++u) for (int v2 = 0; v2 < 3; ++v2)
                        cost += w.weights[u][v2] * d.h[u][v2];
                }
                return cost;
            };
            for (int k_atom = 0; k_atom <= HYD; ++k_atom) {
                auto diff = [&](V v) { return (local(k_atom, v) - local(k_atom, -v)) / (2. * eps); };
                result[i][k_atom] = {diff({eps, 0., 0.}), diff({0., eps, 0.}), diff({0., 0., eps})};
            }
        }
        return result;
    }

    // Exact trial evaluation at proposed backbone x with supplied shell (b, r).
    double evaluate_at(const Chain& x, const Vec& b_use, const Vec& r_use) const {
        const auto& pk = *p;
        auto a = fit::current(pk, x);
        Vec free_frac(3 * n, 1.);
        double cost = 0.;
        for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j) {
            auto d = fit::pair(a[i], a[j], rule);
            cost += d.clash;
            for (int u = 0; u < 3; ++u) for (int v = 0; v < 3; ++v) if (d.h[u][v] > 0.) {
                free_frac[3 * i + u] *= 1. - d.h[u][v];
                free_frac[3 * j + v] *= 1. - d.h[u][v];
            }
        }
        for (int g : pk.active) {
            const auto st = site_terms(law, b_use[g], r_use[g], 1. - free_frac[g],
                                       pk.k[g], pk.logs[g], alpha);
            cost += st.search;
        }
        return cost;
    }

    void install(const Chain& x, const Vec& next_angles, const ShellState& s, double bg_shift) {
        burial = s.b;
        coord = s.r;
        background_change = bg_shift;
        Vec xyz;
        xyz.reserve(24 * n);
        for (const auto& r : x) for (auto v : r) xyz.insert(xyz.end(), {v.x, v.y, v.z});
        auto other = std::make_unique<tips::Packing>(n, aa, data, xyz.data(), burial.data(),
                                                     nullptr, 0, true, false);
        if (rule) fit::restrict_grid(*other, rule);
        other->omit_polar = p->omit_polar;
        other->k = p->k;
        other->state = p->state;
        p = std::move(other);
        angles = next_angles;
    }

    std::vector<crank::Hinge> windows(int mode) const {
        if (mode != 3) return crank::hinges(aa, n, mode);
        std::vector<crank::Hinge> out;
        for (int i = 1; i < n - 1; ++i) {
            if (aa[i] != 12) out.push_back({i, -1});
            out.push_back({i, -2});
        }
        return out;
    }

    restore::Proposal propose_hinge(crank::Hinge h, double theta) const {
        const Chain& x = p->frames;
        if (h.j > 0) {
            Chain y = crank::rotate(x, h, theta);
            Vec updated = crank::update(x, y, angles, h);
            return {std::move(y), std::move(updated)};
        }
        const int k = 3 * n - 2 + (h.j == -1 ? 0 : n) + h.i;
        Vec delta(angles.size()), updated = angles;
        delta[k] = theta;
        updated[k] += theta;
        return {fit::moved(x, delta), std::move(updated)};
    }
};

struct FreshWater {
    ShellCalc calc;
    ShellState initial, proposed;

    explicit FreshWater(const Trial& t) : calc(t.n, t.aa, t.data), initial(calc(t.p->frames)) {
        for (int j = 0; j < 3 * t.n; ++j) {
            if (std::abs(initial.b[j] - t.burial[j]) > 1.e-8)
                throw std::domain_error("initial shell b mismatch");
            if (t.burial[j] >= 0. && std::abs(initial.r[j] - t.coord[j]) > 1.e-8)
                throw std::domain_error("initial shell r mismatch");
        }
    }

    double shift(const ShellState& s) const {
        return (s.burial - initial.burial) + (s.shielded - initial.shielded);
    }

    // Exact shell partial at fixed I and K, including d(K^2/r)/dx and d(V_min)/dx.
    double partial(const Trial& t, const Chain& x) {
        const ShellState s = calc(x);
        double value = shift(s);
        const auto& pk = *t.p;
        for (int g : pk.active) {
            const auto st = site_terms(t.law, s.b[g], s.r[g], 1. - pk.remaining[g],
                                       pk.k[g], pk.logs[g], t.alpha);
            value += st.search;
        }
        return value;
    }

    double evaluate(const Trial& t, const Chain& x) {
        proposed = calc(x);
        return t.evaluate_at(x, proposed.b, proposed.r) + shift(proposed);
    }

    void snapshot(const Trial& t, double* out) {
        const auto& pk = *t.p;
        const ShellState s = calc(pk.frames);
        out[0] = s.burial;
        out[1] = s.shielded;
        const int stride = 3 * t.n;
        for (int g : pk.active) {
            out[2 + g] = s.b[g];
            out[2 + stride + g] = s.r[g];
            out[2 + 2 * stride + g] = 1. - pk.remaining[g];
            out[2 + 3 * stride + g] = pk.k[g];
        }
    }
};

void step_fresh(Trial& t, FreshWater& water, int mode, int slot, double before,
                double* receipt, double* log) {
    const auto options = t.windows(mode);
    const int count = int(std::min({t.windows(1).size(), t.windows(2).size(), t.windows(3).size()}));
    if (!count) throw std::domain_error("empty window list");
    const Chain force = t.contact_gradient();
    auto internal = [&](const Vec& q) { return fit::internal(t.aa, t.spring, q); };
    double best = 0., amount = 0.;
    crank::Hinge pick{-1, -1};
    constexpr double eps = 1.e-5;
    for (int k = 0; k < count; ++k) {
        const crank::Hinge h = options[((8 * k + 2 * slot + 1) * options.size()) / (8 * count)];
        auto a = t.propose_hinge(h, eps), b = t.propose_hinge(h, -eps);
        double diff = internal(a.angle) - internal(b.angle);
        for (int i = 0; i < t.n; ++i) for (int j = 0; j <= HYD; ++j)
            diff += dot(force[i][j], a.x[i][j] - b.x[i][j]);
        const double plus = water.partial(t, a.x);
        diff += plus - water.partial(t, b.x);
        const double slope = diff / (2. * eps);
        if (!std::isfinite(slope)) throw std::domain_error("tangent");
        double alpha = std::min(.25, .40 * 2. * eps / std::max(1.e-14, fit::peak(a.x, b.x)));
        for (int i = 0; i < int(t.angles.size()); ++i) {
            const double limit = (i < 3 * t.n - 2 ? 1. : 3.) * fit::radian;
            const double speed = std::abs(a.angle[i] - b.angle[i]) / (2. * eps);
            if (speed > 0.) alpha = std::min(alpha, limit / speed);
        }
        const double gain = alpha * std::abs(slope);
        if (gain > best) {
            best = gain;
            pick = h;
            amount = -std::copysign(.98 * alpha, slope);
        }
    }
    log[0] = pick.i;
    log[1] = pick.j;
    log[3] = count;
    if (!best) return;
    for (int k = 0; k < 10; ++k, amount *= .5) {
        receipt[0] = k + 1;
        auto q = t.propose_hinge(pick, amount);
        const double peak = fit::peak(t.p->frames, q.x);
        if (peak > .4 || !crank::allowed(t.initial, t.angles, q.angle)) continue;
        const double external = water.evaluate(t, q.x);
        const double score = external + (internal(q.angle) - t.ref);
        if (!(score < before - 1.e-10)) continue;
        t.install(q.x, q.angle, water.proposed, water.shift(water.proposed));
        if (std::abs(t.energy() - score) > 1.e-7) throw std::domain_error("step rebuild");
        log[2] = amount;
        receipt[1] = peak;
        receipt[2] = before - score;
        return;
    }
}

inline int write_output(Trial& t, double* values, int* state, double* positions, char* names,
                        double* field, double* bb, double* angles, double* hits) {
    const int n = t.n;
    auto& pk = *t.p;
    t.energy();
    values[0] = pk.clash;
    values[1] = pk.polar;
    values[2] = t.change();
    values[3] = pk.lag;
    values[4] = t.v_eq;
    values[5] = t.background_change;
    std::copy(t.angles.begin(), t.angles.end(), angles);
    for (int i = 0; i < n; ++i) {
        state[i] = pk.state[i];
        for (int j = 0; j <= OXY; ++j) {
            V v = pk.frames[i][j];
            double* w = bb + 12 * i + 3 * j;
            w[0] = v.x; w[1] = v.y; w[2] = v.z;
        }
        int slot = 10 * i;
        auto atoms = tips::build(pk.frames[i], t.aa[i], pk.state[i]);
        if (atoms.size() > 10) return 301;
        for (const auto& a : atoms) {
            if (a.name.size() >= 5) return 302;
            std::memcpy(names + 5 * slot, a.name.c_str(), a.name.size() + 1);
            double* v = positions + 3 * slot++;
            v[0] = a.pos.x; v[1] = a.pos.y; v[2] = a.pos.z;
        }
    }
    for (int g : pk.active) {
        field[3 * g] = 1. - pk.remaining[g];
        field[3 * g + 1] = pk.k[g];
        field[3 * g + 2] = t.coord[g];
    }
    for (const auto& e : pk.edges) for (auto h : e.get(pk.state).contacts)
        hits[3 * n * h.g + h.h] = 1. - h.free;
    return 0;
}

} // namespace cap

// Export shell calculator (B, S, r_eff, burial, shielded) for verification & calibration.
extern "C" int capacity_shell(int n, const int* aa, const double* data, const double* xyz,
                              double* b_out, double* s_out, double* r_out, double* offsets_out) {
    try {
        Chain frames(n);
        for (int i = 0; i < n; ++i) for (int j = 0; j < 8; ++j) {
            const double* v = xyz + 24 * i + 3 * j;
            frames[i][j] = {v[0], v[1], v[2]};
        }
        cap::ShellCalc calc(n, aa, data);
        const auto st = calc(frames);
        std::copy(st.b.begin(), st.b.end(), b_out);
        std::copy(st.s.begin(), st.s.end(), s_out);
        std::copy(st.r.begin(), st.r.end(), r_out);
        offsets_out[0] = st.burial;
        offsets_out[1] = st.shielded;
        return 0;
    } catch (const std::exception&) { return 501; }
}

// Export Bessel & optimal_k & minimum for independent Python verification.
extern "C" int capacity_bessel_eval(int m, const double* k_in, double* log_i0_out, double* r0_out) {
    try {
        for (int i = 0; i < m; ++i) {
            const auto b = cap::bessel(k_in[i]);
            log_i0_out[i] = b.log_i0;
            r0_out[i] = b.response;
        }
        return 0;
    } catch (const std::exception&) { return 502; }
}

extern "C" int capacity_opt_eval(int m, const double* c_in, const double* r_in,
                                 double* k_out, double* vmin_out) {
    try {
        for (int i = 0; i < m; ++i) {
            k_out[i] = cap::optimal_k(c_in[i], r_in[i]);
            vmin_out[i] = cap::minimum(c_in[i], r_in[i]);
        }
        return 0;
    } catch (const std::exception&) { return 503; }
}

// Measure directional hinge slopes of V_min(c, r) and V_min(B, r) at fixed rotamers
// for disjoint blind-compaction scale calibration.
extern "C" int capacity_slope_probe(int n, const int* aa, const double* data, const double* xyz,
                                    const double* b_in, const double* r_in, const double* spring,
                                    const double* torsions, int mode, int start,
                                    double* slope_clr_out, double* slope_blind_out, int* count_out) {
    try {
        cap::Trial t(n, aa, data, xyz, b_in, r_in, spring, torsions, start, 3,
                     cap::LAW_REFF_EQ, 1.0);
        cap::ShellCalc calc(n, aa, data);
        // Pack 4 sweeps (same as return_comfort scale) so heavy contacts are realistic.
        for (int s = 0; s < 4; ++s) {
            if (s % 2) for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it) t.turn(*it, s);
            else for (const auto& mv : t.p->moves) t.turn(mv, s);
        }
        t.full_packing();
        auto eval_rewards = [&](const Chain& x) {
            const auto st = calc(x);
            auto a = fit::current(*t.p, x);
            cap::Vec free_frac(3 * n, 1.);
            for (int i = 0; i < n; ++i) for (int j = i + 1; j < n; ++j) {
                auto d = fit::pair(a[i], a[j], 3);
                for (int u = 0; u < 3; ++u) for (int v = 0; v < 3; ++v) if (d.h[u][v] > 0.) {
                    free_frac[3 * i + u] *= 1. - d.h[u][v];
                    free_frac[3 * j + v] *= 1. - d.h[u][v];
                }
            }
            double v_clr = 0., v_blind = 0.;
            for (int g : t.p->active) {
                const double c = std::min(st.b[g], 1. - free_frac[g]);
                v_clr += cap::WEIGHT * cap::minimum(c, st.r[g]);
                v_blind += cap::WEIGHT * cap::minimum(st.b[g], st.r[g]);
            }
            return std::pair<double, double>{v_clr, v_blind};
        };
        const auto opts = t.windows(mode);
        constexpr double eps = 1.e-5;
        int k = 0;
        for (auto h : opts) {
            auto pa = t.propose_hinge(h, eps), pb = t.propose_hinge(h, -eps);
            auto va = eval_rewards(pa.x), vb = eval_rewards(pb.x);
            slope_clr_out[k] = (va.first - vb.first) / (2. * eps);
            slope_blind_out[k] = (va.second - vb.second) / (2. * eps);
            ++k;
        }
        *count_out = k;
        return 0;
    } catch (const std::exception&) { return 504; }
}

// Primary study runner.
// values[6]: clash, polar_deficit, internal_change, lag, v_eq, solvent_offset
// ledger: 4 x (16 + 12*n) -> [i, j, amount, count, pre(6), post(6), bb(12*n)]
// history: 4 x 2 x (2 + 12*n) -> [burial, shielded, b(3n), r(3n), I(3n), K(3n)]
// field: 3*n x 3 -> [I, K, r_eff]
extern "C" int capacity_run(int n, const int* aa, const double* data, const double* xyz,
                            const double* b_in, const double* r_in, const double* spring,
                            const double* initial, int start, int gated, int motion, int living,
                            int law, int init_mode, double blind_alpha,
                            double* values, int* state, double* positions, char* names,
                            double* field, double* bb, double* angles, double* hits,
                            double* trace, double* steps, double* ledger, double* history,
                            double* init_hits) {
    try {
        if ((motion != 3 && motion != 4) || gated != 3) return 520;
        if (law < 0 || law > cap::LAW_BLIND_COMP) return 521;
        if (init_mode != 0 && init_mode != 1) return 522;
        if (law == cap::LAW_REFF_EQ && living != 0) return 523;
        cap::Trial t(n, aa, data, xyz, b_in, r_in, spring, initial, start, gated, law, blind_alpha);
        cap::FreshWater water(t);
        if (init_mode == 1 && law != cap::LAW_REFF_EQ) t.warm_init();
        // Record initial heavy-atom contact matrix (after initial state setup, before sweep 0)
        t.energy();
        for (const auto& e : t.p->edges) for (auto h : e.get(t.p->state).contacts)
            init_hits[3 * n * h.g + h.h] = 1. - h.free;

        trace[0] = t.energy();
        for (int s = 0; s < 32; ++s) {
            if (s % 2) for (auto it = t.p->moves.rbegin(); it != t.p->moves.rend(); ++it) t.turn(*it, s);
            else for (const auto& mv : t.p->moves) t.turn(mv, s);
            double* out = trace + 1 + 3 * s;
            out[0] = t.energy();
            if (s % 8 == 3) {
                const int slot = s / 8;
                double* log = ledger + slot * (16 + 12 * n);
                auto record = [&](int side) {
                    double* v = log + 4 + 6 * side;
                    t.energy();
                    v[0] = t.p->clash;
                    v[1] = t.p->polar;
                    v[2] = t.change();
                    v[3] = t.p->lag;
                    v[4] = t.v_eq;
                    v[5] = t.background_change;
                    water.snapshot(t, history + (2 * slot + side) * (2 + 12 * n));
                };
                record(0);
                cap::step_fresh(t, water, motion - 1, slot, out[0], steps + 3 * slot, log);
                record(1);
                double* dest = log + 16;
                for (const auto& row : t.p->frames) for (int j = 0; j <= OXY; ++j) {
                    *dest++ = row[j].x; *dest++ = row[j].y; *dest++ = row[j].z;
                }
            }
            out[1] = t.energy();
            if (living) {
                for (int g : t.p->active) {
                    const double r = cap::eff_r(law, t.coord[g]);
                    const double c = std::min(t.burial[g], 1. - t.p->remaining[g]);
                    double& k = t.p->k[g];
                    k += c * cap::bessel(k).response - 2. * k / r;
                    const double hi = std::max(3.0, 0.5 * r + 2.0);
                    if (!(k >= 0. && k <= hi && std::isfinite(k)))
                        throw std::domain_error("K out of bounds");
                }
            }
            out[2] = t.energy();
        }
        return cap::write_output(t, values, state, positions, names, field, bb, angles, hits);
    } catch (const std::exception&) { return 525; }
}
