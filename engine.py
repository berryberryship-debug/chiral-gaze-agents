"""
chiral-gaze-agents : moteur de simulation (reconstruction).

Reconstruit à partir de la DESCRIPTION des fonctionnalités, sans le code
d'origine. Tout ce qui est marqué [HYPOTHÈSE] est un choix du moteur,
pas une donnée du document : à valider ou remplacer.
"""
from dataclasses import dataclass
import numpy as np

HARMONIC, NEUTRAL, INTRUSIVE = 1, 0, -1


@dataclass
class Params:
    grid: tuple = (6, 6, 3)          # document : 6x6x3 = 108 nœuds
    n_agents: int = 36               # document
    sigma_crit: float = 2.0          # rayon critique (nom du document)
    alpha_mem: float = 0.05          # renforcement mémoire (nom du document)
    mem_decay: float = 0.01          # [HYPOTHÈSE]
    color_rate: float = 0.05         # [HYPOTHÈSE] dérive synesthésique
    color_noise: float = 0.01        # [HYPOTHÈSE]
    turn_rate: float = 0.2           # [HYPOTHÈSE] rotation du regard
    # [HYPOTHÈSE] vulnérabilité selon la zone d'où vient l'autre agent
    vuln_front: float = 1.0
    vuln_side: float = 0.6
    vuln_back: float = 0.3
    k_contagion: float = 0.3         # couche d'humeur (proposée, non validée)
    k_arousal: float = 0.5
    psy_decay: float = 0.1
    seed: int = 0


class Engine:
    def __init__(self, p: Params = Params()):
        self.p = p
        self.rng = np.random.default_rng(p.seed)
        nodes = np.array(list(np.ndindex(*p.grid)), dtype=float)
        idx = self.rng.choice(len(nodes), p.n_agents, replace=False)
        n = p.n_agents
        self.pos = nodes[idx]                                   # (N,3)
        self.theta = self.rng.uniform(-np.pi, np.pi, n)         # regard (plan xy)
        self.color = self.rng.uniform(0, 1, (n, 3))             # RGB
        self.spin = self.rng.choice([HARMONIC, NEUTRAL, INTRUSIVE], n)
        self.M = np.zeros((n, n))                               # M[i,j] : i envers j
        self.valence = np.zeros(n)
        self.arousal = np.zeros(n)
        self.t = 0

    # -- géométrie --------------------------------------------------------
    def _geometry(self):
        d = self.pos[None, :, :] - self.pos[:, None, :]         # d[i,j] = pos_j - pos_i
        dist = np.linalg.norm(d, axis=2)
        np.fill_diagonal(dist, np.inf)
        bearing = np.arctan2(d[..., 1], d[..., 0])              # direction i -> j
        rel = (bearing - self.theta[:, None] + np.pi) % (2 * np.pi) - np.pi
        return dist, rel

    def _vulnerability(self, rel):
        a = np.abs(rel)
        p = self.p
        return np.where(a < np.pi / 3, p.vuln_front,
                        np.where(a < 2 * np.pi / 3, p.vuln_side, p.vuln_back))

    # -- un pas -----------------------------------------------------------
    def step(self, dt: float = 1.0):
        p = self.p
        dist, rel = self._geometry()
        near = np.exp(-(dist / p.sigma_crit) ** 2)              # noyau spatial
        near[~np.isfinite(dist)] = 0.0
        vuln = self._vulnerability(rel)

        familiarity = np.clip(self.M, 0.0, 1.0)                 # immunité
        sign = self.spin[None, :].astype(float)                 # effet de j sur i
        immune = np.where(sign < 0, 1.0 - familiarity, 1.0)     # protège des intrusions
        W = near * vuln * immune                                # poids i <- j

        # mémoire de type hebbien
        self.M += dt * (p.alpha_mem * W * sign - p.mem_decay * self.M)

        # dérive de couleur : attraction pondérée vers les voisins harmoniques
        pull = np.where(sign > 0, W, 0.0)
        norm = pull.sum(1, keepdims=True) + 1e-9
        target = (pull @ self.color) / norm
        has = (pull.sum(1) > 1e-6)[:, None]
        self.color += dt * p.color_rate * np.where(has, target - self.color, 0.0)
        self.color += p.color_noise * self.rng.normal(size=self.color.shape)
        self.color = np.clip(self.color, 0.0, 1.0)

        # regard : se tourne vers le voisin au plus fort poids harmonique
        j = np.argmax(pull, axis=1)
        gain = pull[np.arange(len(j)), j] > 1e-6
        err = np.take_along_axis(rel, j[:, None], axis=1)[:, 0]
        self.theta += dt * p.turn_rate * np.where(gain, err, 0.0)
        self.theta = (self.theta + np.pi) % (2 * np.pi) - np.pi

        # humeur (couche proposée)
        intr = (np.where(sign < 0, W, 0.0)).sum(1)
        w = self.M * near
        v_in = (w @ self.valence) / (np.abs(w).sum(1) + 1e-9)
        self.valence += dt * (p.k_contagion * (v_in - self.valence)
                              + p.k_contagion * (pull.sum(1) - intr) * 0.1
                              - p.psy_decay * self.valence)
        self.arousal += dt * (p.k_arousal * intr - p.psy_decay * self.arousal)
        self.t += 1

    def run(self, steps: int):
        for _ in range(steps):
            self.step()
        return self

    # -- métriques --------------------------------------------------------
    def cohesion(self) -> float:
        pos, neg = (self.M > 0).sum(), (self.M < 0).sum()
        return float((pos - neg) / (pos + neg)) if pos + neg else 0.0


if __name__ == "__main__":
    e = Engine().run(100)
    print(f"t={e.t}  cohésion={e.cohesion():+.3f}  "
          f"valence moy.={e.valence.mean():+.3f}  activation moy.={e.arousal.mean():.3f}")
