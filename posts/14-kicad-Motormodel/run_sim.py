"""Zeichnet die Diagramme des Motor-Modells aus der sim_tran1.csv, die die
InHouse-Vorlage bei jedem Simulationsstart in den Projektordner schreibt.

Usage:  python run_sim.py [pfad/zur/sim_tran1.csv]
        (ohne Argument wird sim_tran1.csv im aktuellen Ordner gelesen)
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sim_tran1.csv")
OUT = Path(__file__).parent / "images"

# Die Maschinenkonstanten des Modells. Jeder Messpin gibt seine Größe als
# Spannung aus: 1 V an /w entspricht 1 rad/s, 1 V an /ia entspricht 1 A, 1 V an
# /tq entspricht 1 N·m.
KE = 900e-6      # Vs/rad
KT = 900e-6      # Nm/A
J = 15e-9        # "F" im elektrischen Ersatzbild
BFRIC = 300e-9   # "S" im elektrischen Ersatzbild
TAU_MECH = J / BFRIC          # 50 ms


def read_csv(path):
    """KiCad schreibt eine Kopfzeile mit den Netznamen, dann eine Zeile je
    Zeitpunkt (Leerzeichen als Trenner, Zeit in s)."""
    rows = [line.split() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()]
    # Die Zeit steht zweimal in der Kopfzeile (als Vektor und als Achse):
    # je Name gilt die erste Spalte.
    index = {}
    for position, name in enumerate(rows[0]):
        index.setdefault(name.lower(), position)
    columns = {name: [] for name in index}
    for row in rows[1:]:
        for name, position in index.items():
            columns[name].append(float(row[position]))
    return columns


def pick(columns, net, fallback=None):
    """Ein Netz suchen: mit Label heißt es /w, ohne Label unconnected-(M1-w-Pad3)."""
    for name in (net, net.lstrip("/")):
        if name in columns:
            return columns[name]
    if fallback:
        for name in columns:
            if fallback in name.replace("_", "-"):
                return columns[name]
    raise SystemExit(f"Spalte {net} fehlt in {CSV}: {sorted(columns)}")


def plot_overview(t_ms, sw, w, ia, tq):
    fig, axes = plt.subplots(2, 2, figsize=(9, 5.6), sharex=True)
    axes.flat[0].plot(t_ms, sw, color="tab:blue")
    axes.flat[0].set(ylabel="$u$(/sw) in V", title="Schaltknoten: 100-Hz-PWM")
    axes.flat[1].plot(t_ms, w, color="tab:orange")
    axes.flat[1].set(ylabel="$n$(/w) in rad/s", title="Drehzahl")
    axes.flat[2].plot(t_ms, ia, color="tab:green")
    axes.flat[2].set(xlabel="$t$ in ms", ylabel="$i$(/ia) in A", title="Ankerstrom")
    axes.flat[3].plot(t_ms, tq, color="tab:red")
    axes.flat[3].set(xlabel="$t$ in ms", ylabel="$M$(/tq) in mN·m", title="Drehmoment")
    for ax in axes.flat:
        ax.grid(alpha=0.3)
    fig.suptitle("Motor_DC im PWM-Betrieb: die vier Messgrößen über 100 ms")
    fig.tight_layout()
    fig.savefig(OUT / "motor_zeitverlauf.png", dpi=150)
    plt.close(fig)


def plot_details(t_ms, w, ia):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3.9))

    ax1.plot(t_ms, w, color="tab:orange")
    ax1.axvline(TAU_MECH * 1000, color="0.4", linestyle="--", linewidth=1)
    ax1.annotate("$J/B_{\\mathrm{fric}}$ = 50 ms",
                 xy=(TAU_MECH * 1000, 0.5), xycoords=("data", "axes fraction"),
                 xytext=(6, 0), textcoords="offset points", fontsize=9, color="0.3")
    ax1.set(xlabel="$t$ in ms", ylabel="$n$(/w) in rad/s",
            title="Anlauf: Drehzahl über 100 ms")
    ax1.grid(alpha=0.3)

    zoom = [(ti, value) for ti, value in zip(t_ms, ia) if ti <= 10]
    ax2.plot([ti for ti, _ in zoom], [value for _, value in zoom], color="tab:green")
    ax2.set(xlabel="$t$ in ms", ylabel="$i$(/ia) in A",
            title="Ausschnitt: Stromrippel im Takt der PWM")
    ax2.grid(alpha=0.3)

    fig.tight_layout()
    fig.savefig(OUT / "motor_anlauf.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    data = read_csv(CSV)
    t_ms = [value * 1000 for value in data["time"]]
    sw = pick(data, "/sw")
    w = pick(data, "/w", fallback="m1-w-pad3")
    ia = pick(data, "/ia", fallback="m1-ia-pad4")
    emf = pick(data, "/emf", fallback="m1-emf-pad5")
    tq = pick(data, "/tq", fallback="m1-tq-pad6")

    plot_overview(t_ms, sw, w, ia, [value * 1000 for value in tq])
    plot_details(t_ms, w, ia)

    at = dict(zip(t_ms, w))

    def near(ms):
        return at[min(at, key=lambda key: abs(key - ms))]

    print(f"gelesen: {CSV.name}")
    print(f"Drehzahl n: {near(5):.0f} rad/s bei 5 ms, {near(50):.0f} rad/s bei 50 ms, "
          f"{near(95):.0f} rad/s bei 95 ms")
    print(f"U(/emf)/n = {emf[-1] / w[-1] * 1e6:.1f} µV·s/rad    (Modell: Ke = {KE * 1e6:.0f})")
    print(f"M(/tq)/i  = {tq[-1] / ia[-1] * 1e6:.1f} µN·m/A      (Modell: Kt = {KT * 1e6:.0f})")
    print(f"Eine mechanische Zeitkonstante J/Bfric = {TAU_MECH * 1000:.0f} ms "
          f"entspricht hier {near(TAU_MECH * 1000):.0f} rad/s")
    print(f"Diagramme geschrieben nach {OUT.name}/")
