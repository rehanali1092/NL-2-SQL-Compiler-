from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Condition:
    attribute: str
    operator: str
    value: str
    connector: str


def _to_number(value: str) -> float | str:
    try:
        return float(value)
    except ValueError:
        return value


def _keep_higher(a: Condition, b: Condition) -> Condition:
    a_val = _to_number(a.value)
    b_val = _to_number(b.value)
    return a if a_val >= b_val else b


def _keep_lower(a: Condition, b: Condition) -> Condition:
    a_val = _to_number(a.value)
    b_val = _to_number(b.value)
    return a if a_val <= b_val else b


def optimize(conditions: list[Condition]) -> list[Condition]:
    if any(cond.connector == 'OR' for cond in conditions):
        return conditions

    grouped: dict[str, list[Condition]] = {}
    order: list[str] = []
    for cond in conditions:
        if cond.attribute not in grouped:
            grouped[cond.attribute] = []
            order.append(cond.attribute)
        grouped[cond.attribute].append(cond)

    result: list[Condition] = []
    for attr in order:
        group = grouped[attr]
        eq_seen: set[str] = set()
        eq_conditions: list[Condition] = []
        gt_conditions: list[Condition] = []
        gte_conditions: list[Condition] = []
        lt_conditions: list[Condition] = []
        lte_conditions: list[Condition] = []
        other_conditions: list[Condition] = []

        for cond in group:
            if cond.operator == 'EQ':
                if cond.value not in eq_seen:
                    eq_seen.add(cond.value)
                    eq_conditions.append(cond)
            elif cond.operator == 'GT':
                gt_conditions.append(cond)
            elif cond.operator == 'GTE':
                gte_conditions.append(cond)
            elif cond.operator == 'LT':
                lt_conditions.append(cond)
            elif cond.operator == 'LTE':
                lte_conditions.append(cond)
            else:
                other_conditions.append(cond)

        selected: list[Condition] = []
        if eq_conditions:
            selected.extend(eq_conditions)

        if gt_conditions:
            best_gt = gt_conditions[0]
            for cond in gt_conditions[1:]:
                best_gt = _keep_higher(best_gt, cond)
            selected.append(best_gt)

        if gte_conditions:
            best_gte = gte_conditions[0]
            for cond in gte_conditions[1:]:
                best_gte = _keep_higher(best_gte, cond)
            selected.append(best_gte)

        if lt_conditions:
            best_lt = lt_conditions[0]
            for cond in lt_conditions[1:]:
                best_lt = _keep_lower(best_lt, cond)
            selected.append(best_lt)

        if lte_conditions:
            best_lte = lte_conditions[0]
            for cond in lte_conditions[1:]:
                best_lte = _keep_lower(best_lte, cond)
            selected.append(best_lte)

        if gt_conditions and gte_conditions:
            gt_cond = next((c for c in selected if c.operator == 'GT'), None)
            gte_cond = next((c for c in selected if c.operator == 'GTE'), None)
            if gt_cond and gte_cond:
                gt_val = _to_number(gt_cond.value)
                gte_val = _to_number(gte_cond.value)
                if isinstance(gt_val, float) and isinstance(gte_val, float):
                    if gt_val >= gte_val:
                        selected = [c for c in selected if c is not gte_cond]
                    else:
                        selected = [c for c in selected if c is not gt_cond]
                else:
                    if str(gt_val) >= str(gte_val):
                        selected = [c for c in selected if c is not gte_cond]
                    else:
                        selected = [c for c in selected if c is not gt_cond]

        if lt_conditions and lte_conditions:
            lt_cond = next((c for c in selected if c.operator == 'LT'), None)
            lte_cond = next((c for c in selected if c.operator == 'LTE'), None)
            if lt_cond and lte_cond:
                lt_val = _to_number(lt_cond.value)
                lte_val = _to_number(lte_cond.value)
                if isinstance(lt_val, float) and isinstance(lte_val, float):
                    if lt_val <= lte_val:
                        selected = [c for c in selected if c is not lte_cond]
                    else:
                        selected = [c for c in selected if c is not lt_cond]
                else:
                    if str(lt_val) <= str(lte_val):
                        selected = [c for c in selected if c is not lte_cond]
                    else:
                        selected = [c for c in selected if c is not lt_cond]

        ordered_selected: list[Condition] = []
        for cond in group:
            if cond in selected and cond not in ordered_selected:
                ordered_selected.append(cond)
        for cond in other_conditions:
            if cond not in ordered_selected:
                ordered_selected.append(cond)

        result.extend(ordered_selected)

    for idx, cond in enumerate(result):
        cond.connector = 'AND' if idx < len(result) - 1 else ''

    return result
