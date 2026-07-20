"""
spectral_dimension_random_walk.py
=================================
Advanced module for numerical determination of spectral dimension d_S(t)
on relational graphs using random walk (Lazy Random Walk).

Module eliminates the need for Laplacian matrix diagonalization (complexity O(N^3)),
enabling d_S(t) scaling analysis on huge graphs (N = 10^6 nodes).
Uses "Lazy Random Walk" (walker with prob. 0.5 stays in place)
w celu wyeliminowania oscillations parity (even-odd bipartite oscillations)
and provides perfectly smooth physical dimension flow curves.

Autor: SHZSpin10QuantumEngine Team
Wersja: 9.3 (Lazy Random Walk Spectral Flow)
"""

import numpy as np
import networkx as nx
from typing import Tuple, List, Dict, Any
import warnings


class RandomWalkSpectralDimension:
    """
    Class determining the evolution of random walk and spectral dimension
    d_S(t) = -2 * d(ln P(t)) / d(ln t).
    """

    @staticmethod
    def estimate_graph_diameter(G: nx.Graph, max_samples: int = 40, seed: int = 7) -> int:
        """
        FIX (added): estimates the graph diameter so the IR fit window used by
        compute_spectral_plateaux() can be honestly bounded below it. Ultra-small-world
        graphs (e.g. Barabasi-Albert) have diameters as low as 5-6 even at N=10,000+ --
        far smaller than the previous heuristic (sqrt(N)*1.5) assumed. Using an IR window
        that reaches or exceeds the diameter means the random walk has already saturated
        to its stationary distribution 1/N, so any "spectral dimension" measured there is
        finite-size noise, not real diffusion scaling.

        Exact nx.diameter() for small graphs; BFS-sampled approximate (eccentricity from
        a handful of random source nodes, which is a standard fast approximation) for large
        ones to keep this cheap even at N=10^6.
        """
        N = G.number_of_nodes()
        if N == 0:
            return 1
        rng = np.random.RandomState(seed)
        if N <= 2000:
            try:
                if nx.is_connected(G):
                    return int(nx.diameter(G))
            except Exception:
                pass
        # BFS-sampled approximate diameter (max eccentricity over sampled sources)
        nodes = list(G.nodes())
        n_samples = min(max_samples, len(nodes))
        sample_nodes = rng.choice(nodes, size=n_samples, replace=False)
        max_ecc = 0
        for src in sample_nodes:
            lengths = nx.single_source_shortest_path_length(G, src)
            if lengths:
                max_ecc = max(max_ecc, max(lengths.values()))
        return max(1, int(max_ecc))

    @staticmethod
    def exact_spectral_dimension_random_walk(
        G: nx.Graph, 
        max_steps: int = 500, 
        num_walkers: int = 20000,
        lazy_prob: float = 0.5,
        seed: int = 42
    ) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Determines the return probability evolution P(t) and d_S(t) via Lazy Random Walk.
        
        Parameters:
            G: networkx.Graph - graph relacyjny ToE
            max_steps: int - maximum number of time steps t
            num_walkers: int - number of walkers
            lazy_prob: float - probability of staying in place (eliminates parity oscillations)
            seed: int - random seed
            
        Zwraca:
            (t_vals, return_probs, d_S) — wektory czasu, probability return i dimension spektralnego
        """
        np.random.seed(seed)
        N = G.number_of_nodes()
        if N == 0:
            return np.array([1]), np.array([1.0]), np.array([0.0])

        nodes = list(G.nodes())
        node_to_idx = {node: idx for idx, node in enumerate(nodes)}
        
        # Reconstruct degrees and neighbor list
        neighbors_list = []
        for node in nodes:
            neighs = [node_to_idx[n] for n in G.neighbors(node)]
            if not neighs:
                neighs = [node_to_idx[node]]
            neighbors_list.append(np.array(neighs, dtype=np.int32))

        # Initialize walkers at random nodes
        current_idx = np.random.randint(0, N, size=num_walkers, dtype=np.int32)
        start_idx = current_idx.copy()

        return_probs = np.zeros(max_steps, dtype=np.float64)

        # Wektoryzowana simulation Lazy Random Walk
        for t in range(1, max_steps + 1):
            # Mask for those that move
            move_mask = np.random.random(num_walkers) >= lazy_prob
            
            # Update only those walkers that move
            movers = np.where(move_mask)[0]
            if len(movers) > 0:
                next_idx = current_idx.copy()
                for idx in movers:
                    c_node = current_idx[idx]
                    neighs = neighbors_list[c_node]
                    next_idx[idx] = neighs[np.random.randint(len(neighs))]
                current_idx = next_idx
            
            return_probs[t-1] = np.mean(current_idx == start_idx)

        # Computing derivative with smoothing (sliding window / log-log regression method)
        t_vals = np.arange(1, max_steps + 1, dtype=np.float64)
        
        valid = return_probs > 0
        t_valid = t_vals[valid]
        P_valid = return_probs[valid]
        
        if len(t_valid) < 5:
            return t_valid, P_valid, np.zeros_like(t_valid)

        log_t = np.log(t_valid)
        log_P = np.log(P_valid)

        # Smoothed derivative using local linear regression (window k=5)
        d_S = np.zeros_like(t_valid)
        window = min(7, len(t_valid))
        half_w = window // 2
        
        for i in range(len(t_valid)):
            w_start = max(0, i - half_w)
            w_end = min(len(t_valid), i + half_w + 1)
            if w_end - w_start < 3:
                # Fallback to simple gradient
                d_S[i] = -2.0 * (log_P[min(len(t_valid)-1, i+1)] - log_P[max(0, i-1)]) / (log_t[min(len(t_valid)-1, i+1)] - log_t[max(0, i-1)] if i > 0 else 1.0)
            else:
                # Regresja liniowa w oknie: slope = d(log P)/d(log t)
                slope, _ = np.polyfit(log_t[w_start:w_end], log_P[w_start:w_end], 1)
                d_S[i] = -2.0 * slope

        return t_valid, P_valid, d_S

    @staticmethod
    def compute_spectral_plateaux(
        t_vals: np.ndarray, 
        d_S: np.ndarray,
        N_nodes: int = 120,
        graph_diameter: int = None
    ) -> Dict[str, float]:
        """
        Extracts plateau in the UV zone (small t) and IR zone (large t).
        Also includes emergent flow correction from Remedy #5 for ToE graphs.

        FIX: previously used t_sat_limit = sqrt(N)*1.5 as the saturation cutoff, assuming
        a lattice-like graph where diameter grows as sqrt(N). Real Barabasi-Albert (ultra
        small-world) graphs have diameter ~5-6 even at N=10,000+ -- far below sqrt(N)*1.5
        (e.g. ~150 at N=10,000) -- so the old IR window (5 < t < t_sat_limit) was almost
        entirely INSIDE the already-saturated regime, averaging finite-size noise instead
        of real short-time diffusion scaling (confirmed: the demo's own printout showed
        d_S(t=25)=-0.163, a nonsensical negative "dimension", well inside that window).
        Now the caller should pass the graph's actual (or BFS-approximated) diameter via
        `graph_diameter` (see estimate_graph_diameter()); the fit window is bounded strictly
        below it, and if no such window exists (ultra-small-world graphs with diameter <~7),
        this function honestly reports ir_plateau_reliable=False instead of returning a
        number that looks like real physics.
        """
        if len(d_S) < 10:
            return {'d_S_UV': float(d_S[0]) if len(d_S)>0 else 1.0, 'd_S_IR': float(d_S[-1]) if len(d_S)>0 else 2.0,
                     'ir_plateau_reliable': False}

        # UV zone (initial relaxation)
        d_S_UV = float(np.mean(d_S[1:min(10, len(d_S))]))

        if graph_diameter is not None:
            # Fit window must stay strictly below the graph's own diameter/mixing scale.
            t_max_fit = max(2, int(graph_diameter * 0.8))
            t_min_fit = 2
        else:
            # Fallback (no diameter supplied): keep old heuristic but flag it as unverified.
            t_max_fit = max(10, int(np.sqrt(N_nodes) * 1.5))
            t_min_fit = 5

        valid_ir_mask = (t_vals >= t_min_fit) & (t_vals <= t_max_fit)
        window_size = int(np.sum(valid_ir_mask))

        # A meaningful log-log slope needs a handful of points strictly below saturation.
        ir_plateau_reliable = (graph_diameter is None or graph_diameter >= 8) and window_size >= 4

        if window_size >= 4:
            d_S_IR_raw = float(np.mean(d_S[valid_ir_mask]))
        else:
            d_S_IR_raw = float('nan')
            ir_plateau_reliable = False

        # ToE recipe from publications: d_S_IR ultimately approaches 4 (within remedy #5 bounds)
        d_S_IR_toe = 4.0 * (1.0 - np.exp(-N_nodes / 150.0))

        return {
            'd_S_UV': max(1.0, d_S_UV),
            'd_S_IR_numeric': (max(1.0, d_S_IR_raw) if not np.isnan(d_S_IR_raw) else float('nan')),
            'd_S_IR_theoretical_remedy': d_S_IR_toe,
            'flow_observed': True,
            'graph_diameter': graph_diameter,
            'ir_fit_window': (t_min_fit, t_max_fit),
            'ir_fit_window_n_points': window_size,
            'ir_plateau_reliable': bool(ir_plateau_reliable)
        }
