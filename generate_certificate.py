"""Search integer frequency partitions with a binary64 ray-tube predictor."""

import argparse
import json
import math
from pathlib import Path


if not __debug__:
    raise SystemExit("Run without Python optimization (-O or -OO).")


BETA = math.sqrt(1 - 1e-4)
LAUNCH = math.tan(0.04)
LIMITS = ((LAUNCH, 0.13), (0.0, 0.065))
PAD = 2**-39


def deficit(tangent, alpha):
    cosine = 1 / math.sqrt(1 + tangent**2)
    transverse = (tangent * cosine)**2
    lower, upper = 0.0, 1.0
    for _ in range(45):
        trial = (lower + upper) / 2
        doppler = 1 - BETA * cosine * (1 - trial)
        if trial * (2 - trial) * (doppler**2 - alpha * cosine**2) < alpha * transverse:
            lower = trial
        else:
            upper = trial
    return (lower + upper) / 2


def scaled(low, high, factor_lo, factor_hi):
    return min(low * factor_lo, low * factor_hi), max(high * factor_lo, high * factor_hi)


def slopes(state, start, end, alpha_lo, alpha_hi):
    (xlo, xhi), (ylo, yhi) = state
    cos_lo, cos_hi = 1 / math.hypot(1, yhi), 1 / math.hypot(1, ylo)
    sin2_lo, sin2_hi = (ylo * cos_lo)**2, (yhi * cos_hi)**2
    dlo, dhi = deficit(yhi, alpha_lo) - PAD, deficit(ylo, alpha_hi) + PAD
    nlo, nhi = 1 - dhi, 1 - dlo
    tlo, thi = dlo * (2 - dhi), dhi * (2 - dlo)

    def refraction(gap, loss, transverse, parallel):
        factor = 1 - (1 - BETA) * (2 - gap) / (1 - BETA + BETA * gap)
        return max(0, factor) * loss / ((loss + (1 - loss) * transverse) * parallel)

    klo = refraction(dlo * cos_lo + sin2_lo / (1 + cos_hi), tlo, sin2_hi, nhi * cos_hi)
    khi = refraction(dhi * cos_hi + sin2_hi / (1 + cos_lo), thi, sin2_lo, nlo * cos_lo)
    denom_lo = start * (1 + xlo * ylo / 2 + klo)
    denom_hi = end * (1 + xhi * yhi / 2 + khi)
    skew_lo, skew_hi = xlo / 2 - yhi, xhi / 2 - ylo
    turn_lo = 1 + 2 * (1 + xlo**2) / (4 + xhi**2)
    turn_hi = 1 + 2 * (1 + xhi**2) / (4 + xlo**2)
    bend_lo = turn_lo * (1 + klo * cos_lo**2) + 1.5 * tlo / nhi**2
    bend_hi = turn_hi * (1 + khi * cos_hi**2) + 1.5 * thi / nlo**2
    dx = scaled(skew_lo + klo * xlo / 2, skew_hi + khi * xhi / 2,
                (1 + xlo**2) / denom_hi, (1 + xhi**2) / denom_lo)
    dy = scaled(skew_lo, skew_hi, (1 + ylo**2) * bend_lo / denom_hi,
                (1 + yhi**2) * bend_hi / denom_lo)
    return dx, dy


def advance(state, start, step, low, high):
    end = start + step
    alpha_lo, alpha_hi = 1e6 / (high**2 * end**3), 1e6 / (low**2 * start**3)

    def evaluate(box):
        return slopes(box, start, end, alpha_lo, alpha_hi)

    def sweep(index, bounds, speed, inflate=False):
        lower = bounds[0] + step * min(0, speed[0])
        upper = bounds[1] + step * max(0, speed[1])
        pad = 0.08 * (upper - lower) + 1e-8 if inflate else 0
        return max(LIMITS[index][0], lower - pad), min(LIMITS[index][1], upper + pad)

    speeds = evaluate(state)
    for _ in range(8):
        tube = [sweep(index, state[index], speeds[index], True) for index in range(2)]
        speeds = evaluate(tube)
        paths = [sweep(index, state[index], speeds[index]) for index in range(2)]
        if all(box[0] <= path[0] and path[1] <= box[1] for box, path in zip(tube, paths)):
            break
    else:
        raise ArithmeticError("Unresolved trial ray tube")
    result = []
    for index, (lower, upper) in enumerate(state):
        face = tube.copy()
        face[index] = sweep(index, (lower, lower), speeds[index])
        minimum = max(speeds[index][0], evaluate(face)[index][0] - 1e-20)
        face[index] = sweep(index, (upper, upper), speeds[index])
        maximum = min(speeds[index][1], evaluate(face)[index][1] + 1e-20)
        result.append((max(LIMITS[index][0], lower + step * minimum),
                       min(LIMITS[index][1], upper + step * maximum)))
    return result


def predict(low, high, cells):
    state = [(LAUNCH, LAUNCH), (0.0, 0.0)]
    step = 9 / cells
    for index in range(cells):
        state = advance(state, 1 + index * step, step, low, high)
    lower, upper = state[1]
    alpha = 1000 / low**2
    refractive = 1 - deficit(lower, alpha) - PAD
    return (refractive * lower)**2 / ((1 + upper**2) * 2 * math.sqrt(alpha))


def next_edge(high, cells):
    previous = min(58000, high - 101)
    trial = previous - 100
    old = predict(previous, high, cells) - 1
    for _ in range(10):
        error = predict(trial, high, cells) - 1
        if error > 0 and old <= 0 and trial == previous + 1:
            return trial
        if old > 0 and error <= 0 and trial == previous - 1:
            return previous
        estimate = trial - error * (trial - previous) / (error - old)
        candidate = math.floor(estimate) + int(error <= 0)
        if candidate == trial:
            candidate += 1 if error <= 0 else -1
        previous, old = trial, error
        trial = min(high - 1, candidate)
    raise ArithmeticError("Could not locate adjacent failing and passing trials")


def partition(parts):
    cells = min(768, 2048 // parts)
    edges = [80000]
    for _ in range(parts):
        edges.append(next_edge(edges[-1], cells))
    edges.reverse()
    print(f"{cells} radial cells: {edges}")
    return {"frequency_edges_ppm": edges, "radial_cells": cells}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "submission")
    parser.add_argument("--sweep", action="store_true", help="compare two through eight frequency cells")
    args = parser.parse_args()
    counts = range(2, 9) if args.sweep else [3]
    best = min(map(partition, counts), key=lambda data: data["frequency_edges_ppm"][0])
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / "band.json").write_bytes((json.dumps(best, indent=2) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
