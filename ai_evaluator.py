import argparse
import json

from ai_agent import RandomDeploymentAgent, TowerState, TroopDeploymentAgent, TOWER_VALUES, UNIT_SPECS


DEFAULT_TOWERS = [
    TowerState((3, 3), "normal", 1000),
    TowerState((9, 3), "normal", 1000),
    TowerState((14, 3), "normal", 1000),
    TowerState((16, 11), "normal", 1000),
    TowerState((16, 13), "normal", 1000),
    TowerState((14, 9), "evil", 2000),
    TowerState((7, 7), "evil", 2000),
    TowerState((5, 7), "evil", 2000),
    TowerState((7, 11), "king", 3000),
    TowerState((9, 9), "king", 3000),
    TowerState((9, 10), "king", 3000),
    TowerState((10, 10), "king", 3000),
    TowerState((10, 9), "king", 3000),
]


def evaluate_agent(agent, budget=1000, towers=None, max_steps=12):
    towers = list(towers or DEFAULT_TOWERS)
    gold = budget
    plan = []
    total_damage_power = 0
    total_path_length = 0
    target_pressure = 0
    captured_tower_value = 0

    for _ in range(max_steps):
        action = agent.choose_action(gold, towers)
        if action is None:
            break

        spec = UNIT_SPECS[action.unit_type]
        target_tower = next((tower for tower in towers if tower.position == action.target_cell), None)
        tower_value = TOWER_VALUES.get(target_tower.tower_type, target_tower.hp) if target_tower else 0
        gold -= spec["cost"]
        plan.append(action)
        if hasattr(agent, "record_deployment"):
            agent.record_deployment(action)
        total_damage_power += spec["damage"] * spec["speed"]
        total_path_length += action.path_length
        target_pressure += max(0, 25 - action.path_length)
        captured_tower_value += tower_value

        towers = [tower for tower in towers if tower.position != action.target_cell]
        if not towers or gold < min(spec["cost"] for spec in UNIT_SPECS.values()):
            break

    score = captured_tower_value * 1.5 + total_damage_power + target_pressure * 12 - total_path_length * 2 + gold * 0.2
    return {
        "deployments": len(plan),
        "remaining_gold": gold,
        "unique_targets": len({action.target_cell for action in plan}),
        "captured_value": captured_tower_value,
        "avg_path_length": round(total_path_length / max(1, len(plan)), 2),
        "score": round(score, 2),
        "plan": plan,
    }


def compare_agents(blocked_cells, budget=1000, max_steps=12):
    heuristic = TroopDeploymentAgent(blocked_cells)
    random_agent = RandomDeploymentAgent(blocked_cells)

    return {
        "heuristic": evaluate_agent(heuristic, budget=budget, max_steps=max_steps),
        "random_baseline": evaluate_agent(random_agent, budget=budget, max_steps=max_steps),
    }


def summarize_comparison(result):
    heuristic = result["heuristic"]
    baseline = result["random_baseline"]
    baseline_score = baseline["score"] or 1
    baseline_captured_value = baseline["captured_value"] or 1
    return {
        "score_lift_pct": round((heuristic["score"] - baseline["score"]) / baseline_score * 100, 2),
        "captured_value_lift_pct": round(
            (heuristic["captured_value"] - baseline["captured_value"]) / baseline_captured_value * 100,
            2,
        ),
        "deployment_lift": heuristic["deployments"] - baseline["deployments"],
        "unique_target_lift": heuristic["unique_targets"] - baseline["unique_targets"],
        "avg_path_delta": round(heuristic["avg_path_length"] - baseline["avg_path_length"], 2),
    }


def serializable_result(result):
    clean = {}
    for agent_name, metrics in result.items():
        clean[agent_name] = {
            key: value
            for key, value in metrics.items()
            if key != "plan"
        }
        clean[agent_name]["plan"] = [
            {
                "unit_type": action.unit_type,
                "spawn_cell": action.spawn_cell,
                "target_cell": action.target_cell,
                "path_length": action.path_length,
                "score": round(action.score, 2),
            }
            for action in metrics["plan"]
        ]
    clean["summary"] = summarize_comparison(result)
    return clean


def format_comparison(result, budget, max_steps):
    summary = summarize_comparison(result)
    lines = [
        f"AI planning benchmark (budget={budget}, max_steps={max_steps})",
        "",
        "| Agent | Deployments | Unique Targets | Captured Value | Avg Path | Remaining Gold | Score |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    labels = {
        "heuristic": "Heuristic deployment agent",
        "random_baseline": "Random baseline",
    }
    for key in ("heuristic", "random_baseline"):
        metrics = result[key]
        lines.append(
            f"| {labels[key]} | {metrics['deployments']} | {metrics['unique_targets']} | "
            f"{metrics['captured_value']} | {metrics['avg_path_length']} | "
            f"{metrics['remaining_gold']} | {metrics['score']} |"
        )
    lines.extend(
        [
            "",
            f"Captured value lift vs random baseline: {summary['captured_value_lift_pct']}%",
            f"Score lift vs random baseline: {summary['score_lift_pct']}%",
            f"Deployment lift: {summary['deployment_lift']}",
            f"Unique target lift: {summary['unique_target_lift']}",
            f"Average path delta: {summary['avg_path_delta']}",
        ]
    )
    return "\n".join(lines)


def parse_args():
    parser = argparse.ArgumentParser(description="Run the headless AI planning benchmark.")
    parser.add_argument("--budget", type=int, default=1000, help="Gold budget available to each agent.")
    parser.add_argument("--max-steps", type=int, default=12, help="Maximum deployment decisions per agent.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable metrics.")
    return parser.parse_args()


def main():
    args = parse_args()

    import os

    os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

    from ValueSetting import block

    result = compare_agents(block, budget=args.budget, max_steps=args.max_steps)
    if args.json:
        print(json.dumps(serializable_result(result), indent=2))
    else:
        print(format_comparison(result, budget=args.budget, max_steps=args.max_steps))


if __name__ == "__main__":
    main()
