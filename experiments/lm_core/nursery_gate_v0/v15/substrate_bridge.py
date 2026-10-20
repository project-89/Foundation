"""Substrate Bridge: stream substrate state to the Lab UI.

This module provides:
1. State extraction from the organism
2. JSON serialization for the Lab
3. File output for manual loading
4. WebSocket server for live streaming (optional)

Usage:
    from substrate_bridge import SubstrateBridge

    bridge = SubstrateBridge(organism, scaffold)

    # Save state to file (load in Lab via "Load File")
    bridge.save_state("state.json")

    # Get state dict (paste in Lab)
    state = bridge.get_state()

    # Start streaming server (future: connect Lab via WebSocket)
    bridge.serve(port=8765)
"""

from __future__ import annotations
import json
import numpy as np
from dataclasses import dataclass, asdict
from typing import Optional, Callable
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from w1 import organism_w1 as org
from w1.organism_w1 import Organism, P, L, langevin, decode, pair_moments, init_state


def complex_to_lists(arr: np.ndarray) -> dict:
    """Convert complex array to re/im lists for JSON."""
    return {
        're': np.real(arr).flatten().tolist(),
        'im': np.imag(arr).flatten().tolist()
    }


def compute_coherence(phases: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Compute mean resultant length (coherence) per module."""
    coherence = np.zeros(n_modules)
    for m in range(n_modules):
        mask = module_idx == m
        if not mask.any():
            continue
        z = np.exp(1j * phases[mask])
        coherence[m] = np.abs(z.mean())
    return coherence


def compute_module_response(amplitudes: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Mean amplitude per module."""
    response = np.zeros(n_modules)
    for m in range(n_modules):
        mask = module_idx == m
        if mask.any():
            response[m] = amplitudes[mask].mean()
    return response


def compute_module_bonds(C: np.ndarray, module_idx: np.ndarray, n_modules: int) -> np.ndarray:
    """Total |C_ij| within each module."""
    bonds = np.zeros(n_modules)
    for m in range(n_modules):
        mask = module_idx == m
        idx = np.where(mask)[0]
        if len(idx) > 0:
            C_mod = C[np.ix_(idx, idx)]
            bonds[m] = np.abs(C_mod).sum()
    return bonds


def compute_energy(w: np.ndarray, organism: Organism) -> float:
    """Compute Hamiltonian energy of current state."""
    from v05 import organism as v05
    b = organism.body
    mu, g, s = v05.mu_g_vectors(b)
    modidx = b.module_index()
    return float(v05.energy(w, organism.C, mu, g, s, b.lam, modidx, b.modules).mean())


def compute_eigenvalues(C: np.ndarray, top_k: int = 20) -> np.ndarray:
    """Top-k eigenvalues of coupling matrix."""
    try:
        eigvals = np.linalg.eigvalsh(C)
        return np.sort(eigvals)[-top_k:][::-1]
    except:
        return np.zeros(top_k)


@dataclass
class SubstrateState:
    """Complete state snapshot for the Lab UI."""

    # Metadata
    n: int
    modules: int
    T: float
    episode: int

    # Oscillator state
    phases: list
    amplitudes: list

    # Coupling matrix (flattened magnitude)
    C_mag: list

    # Module metrics
    coherence: list
    response: list
    bonds: list

    # Global metrics
    energy: float
    global_coherence: float
    total_bonds: float

    # Eigenvalue spectrum
    eigenvalues: list

    # Episode info
    action: int
    reward: float
    cue_idx: int

    def to_json(self) -> str:
        """Convert to Lab-compatible JSON format."""
        # Custom encoder to handle numpy types
        def default(obj):
            if isinstance(obj, (np.integer,)):
                return int(obj)
            if isinstance(obj, (np.floating,)):
                return float(obj)
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            raise TypeError(f'Object of type {type(obj)} is not JSON serializable')

        return json.dumps({
            'meta': {
                'n': self.n,
                'modules': self.modules,
                'T': self.T,
                'episode': self.episode
            },
            'oscillators': {
                'phases': self.phases,
                'amplitudes': self.amplitudes
            },
            'couplings': {
                'C_mag': self.C_mag
            },
            'modules': {
                'coherence': self.coherence,
                'response': self.response,
                'bonds': self.bonds
            },
            'metrics': {
                'energy': self.energy,
                'globalCoherence': self.global_coherence,
                'totalBonds': self.total_bonds
            },
            'eigenvalues': self.eigenvalues,
            'episode': {
                'action': self.action,
                'reward': self.reward,
                'cue_idx': self.cue_idx
            }
        }, indent=2, default=default)


class SubstrateBridge:
    """Bridge between Python substrate and Lab UI."""

    def __init__(self, organism: Organism, scaffold=None):
        self.organism = organism
        self.scaffold = scaffold
        self.episode_count = 0
        self.last_action = -1
        self.last_reward = 0.0
        self.last_cue_idx = -1
        self.last_w = None

    def extract_state(self, w: Optional[np.ndarray] = None) -> SubstrateState:
        """Extract current substrate state for visualization."""
        org = self.organism

        # Use provided state or generate from rest
        if w is None:
            w = self.last_w if self.last_w is not None else org.rest(1, org.rng)

        # Ensure w is 1D (take first batch element if batched)
        if w.ndim > 1:
            w = w[0]

        phases = np.angle(w)
        amplitudes = np.abs(w)

        module_idx = org.body.module_index()
        n_modules = org.body.modules

        # Module metrics
        coherence = compute_coherence(phases, module_idx, n_modules)
        response = compute_module_response(amplitudes, module_idx, n_modules)
        bonds = compute_module_bonds(org.C, module_idx, n_modules)

        # Global metrics
        energy = compute_energy(w[None, :], org)
        global_coherence = float(np.abs(np.mean(np.exp(1j * phases[32:]))))  # hidden units only
        total_bonds = float(np.abs(org.C).sum())

        # Eigenvalues
        eigenvalues = compute_eigenvalues(org.C)

        return SubstrateState(
            n=org.N,
            modules=n_modules,
            T=org.phys.T,
            episode=self.episode_count,
            phases=phases.tolist(),
            amplitudes=amplitudes.tolist(),
            C_mag=np.abs(org.C).flatten().tolist(),
            coherence=coherence.tolist(),
            response=response.tolist(),
            bonds=bonds.tolist(),
            energy=energy,
            global_coherence=global_coherence,
            total_bonds=total_bonds,
            eigenvalues=eigenvalues.tolist(),
            action=self.last_action,
            reward=self.last_reward,
            cue_idx=self.last_cue_idx
        )

    def update_episode(self, w: np.ndarray, action: int, reward: float, cue_idx: int):
        """Record episode results."""
        self.last_w = w
        self.last_action = action
        self.last_reward = reward
        self.last_cue_idx = cue_idx
        self.episode_count += 1

    def get_state(self, w: Optional[np.ndarray] = None) -> dict:
        """Get state as dict (for programmatic use)."""
        state = self.extract_state(w)
        return json.loads(state.to_json())

    def save_state(self, path: str, w: Optional[np.ndarray] = None):
        """Save state to JSON file for Lab loading."""
        state = self.extract_state(w)
        with open(path, 'w') as f:
            f.write(state.to_json())
        print(f"State saved to {path}")

    def print_state(self, w: Optional[np.ndarray] = None):
        """Print state JSON (for copy-paste to Lab)."""
        state = self.extract_state(w)
        print(state.to_json())


# =============================================================================
# INTEGRATION WITH MINIMAL SCAFFOLD
# =============================================================================

def integrate_with_scaffold(scaffold, bridge: SubstrateBridge):
    """Wrap scaffold methods to auto-update bridge."""

    original_present = scaffold.present
    original_reward = scaffold.reward

    def wrapped_present(cue, cue_mask, **kw):
        w_final, action, reg = original_present(cue, cue_mask, **kw)
        bridge.last_w = w_final
        return w_final, action, reg

    scaffold.present = wrapped_present
    return scaffold


# =============================================================================
# LIVE STREAMING SERVER
# =============================================================================

class LiveServer:
    """WebSocket server for live streaming to Lab UI.

    Usage:
        server = LiveServer(port=8765)
        server.start()  # runs in background thread

        # During training, push state after each episode:
        server.push(bridge)
    """

    def __init__(self, port: int = 8765):
        self.port = port
        self.clients = set()
        self.bridge = None
        self.running = False
        self._loop = None
        self._thread = None
        self._pending_states = []

    def start(self):
        """Start server in background thread."""
        import threading
        self._thread = threading.Thread(target=self._run_server, daemon=True)
        self._thread.start()
        import time
        time.sleep(0.5)  # let server start

    def _run_server(self):
        import asyncio
        try:
            import websockets
        except ImportError:
            print("ERROR: pip install websockets")
            return

        self._loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self._loop)
        self.running = True

        async def handler(websocket, path=None):
            self.clients.add(websocket)
            print(f"[Lab] Connected ({len(self.clients)} clients)")
            try:
                # Send current state immediately
                if self.bridge:
                    state = self.bridge.extract_state()
                    await websocket.send(state.to_json())

                async for message in websocket:
                    try:
                        cmd = json.loads(message)
                        if cmd.get('type') == 'get_state' and self.bridge:
                            state = self.bridge.extract_state()
                            await websocket.send(state.to_json())
                    except:
                        pass
            except Exception as e:
                pass
            finally:
                self.clients.discard(websocket)
                print(f"[Lab] Disconnected ({len(self.clients)} clients)")

        async def main():
            import websockets
            async with websockets.serve(handler, "localhost", self.port):
                print(f"[Lab] Server ready: ws://localhost:{self.port}")
                print(f"[Lab] Open substrate_lab.html in browser")
                while self.running:
                    # Push any pending states
                    while self._pending_states and self.clients:
                        msg = self._pending_states.pop(0)
                        await asyncio.gather(*[c.send(msg) for c in self.clients], return_exceptions=True)
                    await asyncio.sleep(0.02)

        self._loop.run_until_complete(main())

    def set_bridge(self, bridge: SubstrateBridge):
        """Set bridge for state extraction."""
        self.bridge = bridge

    def push(self, bridge: SubstrateBridge = None):
        """Push current state to all connected clients."""
        b = bridge or self.bridge
        if b:
            self._pending_states.append(b.extract_state().to_json())

    def stop(self):
        self.running = False


# Global server instance
_server = None

def get_server(port: int = 8765) -> LiveServer:
    """Get or create the global live server."""
    global _server
    if _server is None:
        _server = LiveServer(port)
        _server.start()
    return _server


def live_run(scaffold, bridge: SubstrateBridge, cues: list, masks: list, reward_fn,
             episodes: int = 100, server: LiveServer = None):
    """Run training with live streaming to Lab.

    Usage:
        live_run(scaffold, bridge, [cue1, cue2], [mask1, mask2], reward_fn, episodes=50)
    """
    if server is None:
        server = get_server()
    server.set_bridge(bridge)

    import time
    n_cues = len(cues)
    results = []

    for ep in range(episodes):
        # Cycle through cues
        idx = ep % n_cues
        cue, mask = cues[idx], masks[idx]

        # Present and get action
        w_final, action, _ = scaffold.present(cue, mask)
        reward, target = reward_fn(idx, action)

        # Update bridge and push to Lab
        bridge.update_episode(w_final, action, reward, idx)
        server.push()

        # Learn
        success = reward > 0.5
        scaffold.reward(cue, mask, target, success)

        results.append({'episode': ep, 'cue': idx, 'action': action, 'reward': reward})

        # Small delay so Lab can keep up
        time.sleep(0.05)

        if (ep + 1) % 10 == 0:
            recent = results[-10:]
            acc = sum(r['reward'] for r in recent) / 10
            print(f"[Episode {ep+1}] accuracy={acc:.1%}")

    return results


# =============================================================================
# SMOKE TEST
# =============================================================================

if __name__ == "__main__":
    print("Building substrate for bridge test...")

    # Build organism
    from w1.organism_w1 import Body, Physics
    body = Body(n_hidden=32, modules=16, lam=1.0, mu_h=-0.2)
    organism = Organism.grow(body, structure_seed=42, rng_seed=0, triad=True)

    # Create bridge
    bridge = SubstrateBridge(organism)

    # Settle and extract state
    print("Settling substrate...")
    cue = np.random.default_rng(1).uniform(0, 2*np.pi, 16)
    mask = np.ones(16, dtype=bool)
    w = organism.settle(cue, mask)

    # Update and save
    bridge.update_episode(w, action=0, reward=1.0, cue_idx=3)

    print("\n--- State JSON (copy to Lab 'Paste State') ---")
    bridge.print_state()

    # Save to file
    out_path = "/tmp/substrate_state.json"
    bridge.save_state(out_path)
    print(f"\nState also saved to: {out_path}")
    print("Load in Lab via 'Load File' button")
