# Finding examples

These fictional Python excerpts illustrate how to trace and challenge a candidate. They are examples of review reasoning.

## Supported finding

`api/exports.py` passes a team ID validated against the session and a list selected by the request to `enqueue_export`. The list may be empty. The worker exports the rows returned by `rows_for`.

```diff
 def rows_for(team_id, selected_ids):
-    return store.for_team(team_id).where_ids(selected_ids)
+    query = store.for_team(team_id)
+    return query.where_ids(selected_ids) if selected_ids else query
```

The query contract defines `where_ids([])` as matching zero rows. The worker test has data for the team and selects one row, so its count assertion never exercises the empty-list branch.

**Medium · Preserve empty selection in exports** (`worker/exports.py:18`, changed return). An export request with an empty selection reaches this branch from `api/exports.py:42`. At base it exported zero rows. It now exports every row for the team, including rows the requester left out. Apply the ID filter to empty selections as well. Test an empty selection against a team with existing rows and assert that the export contains zero data rows.

## Rejected candidate

```diff
 def fee(plan):
-    return table.get(plan, 0)
+    return table[plan]
```

A candidate claims that an unknown plan now raises during billing. Inspecting the caller, request parser, and worker shows that the private helper accepts a validated enum, the table contains every enum member, and the worker validates stored values with the same parser before calling it. The parser rejects unknown values on both revisions. Both supported entry points stop before the lookup for the proposed trigger, so drop the candidate.

## Conditional candidate

A shipment report now admits returns. On both revisions, the index keeps only the first row for each configured label. The shipped labels are distinct, so the same input yields all shipments on both revisions and adds returns at head. Reject the claim that the PR drops shipments with shipped settings. The loader accepts duplicate labels despite a uniqueness requirement, so record that validation gap at lower urgency. If a return and a shipment collide and the return comes first, head could omit a shipment that base kept. Keep that data-loss claim conditional until there is evidence of a collision in a supported scenario.
